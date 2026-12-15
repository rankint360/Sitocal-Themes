"""Assemble the production theme library from versioned deployment ZIPs."""

import argparse
import html
from html.parser import HTMLParser
import json
import re
import posixpath
import hashlib
import shutil
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit, urljoin
from zipfile import ZipFile

RELEASE = re.compile(r"([a-z0-9]+(?:-[a-z0-9]+)*)-netlify-deploy-v(\d+(?:\.\d+)+)\.zip")
ATTRIBUTE_PATH = re.compile(r"""(\b(?:href|src|action|poster|data-src|content)\s*=\s*['"])/(?!/)""", re.I)
CSS_PATH = re.compile(r"""(url\(\s*['"]?)/(?!/)""", re.I)
CSS_URL = re.compile(r"url\(\s*([^)]*?)\s*\)", re.I)

def prefix_css(content, slug, is_html=False):
    def rewrite(match):
        value = match[1].strip()
        quote = re.match(r'''^(?:["']|&quot;|&apos;|&#0*(?:34|39);|&#x0*(?:22|27);)''', value, re.I)
        wrapper = quote[0] if quote and value.lower().endswith(quote[0].lower()) else ""
        raw = value[len(wrapper):-len(wrapper)] if wrapper else value
        if is_html and re.match(r"^(?:\./)?assets/", raw):
            raw = "/" + raw.removeprefix("./")
        if raw.startswith("/") and not raw.startswith(("//", f"/{slug}/")):
            raw = f"/{slug}" + raw
        return "url(" + wrapper + raw + wrapper + ")"
    return CSS_URL.sub(rewrite, content)
STATIC_LINK = re.compile(r"""\b(?:href|src|poster)\s*=\s*['"](/(?!/)[^'"]*)""", re.I)


def latest_releases(repo):
    releases = {}
    for path in sorted(repo.glob("*/*-netlify-deploy-v*.zip")):
        match = RELEASE.fullmatch(path.name)
        if not match:
            raise ValueError(f"Unrecognized deployment archive: {path}")
        slug, version = match.groups()
        parts = tuple(int(part) for part in version.split("."))
        key = parts + (0,) * max(0, 3 - len(parts))
        previous = releases.get(slug)
        if previous and (key == previous[0] or path.parent != previous[1].parent):
            raise ValueError(f"Ambiguous release for {slug}: {path}")
        if previous is None or key > previous[0]:
            releases[slug] = (key, path)
    return releases


def unpack_theme(archive, slug, output):
    destination = output / slug
    destination.mkdir()
    seen = set()
    with ZipFile(archive) as package:
        for entry in package.infolist():
            path = PurePosixPath(entry.filename)
            if path.is_absolute() or ".." in path.parts or "\\" in entry.filename or ":" in entry.filename:
                raise ValueError(f"Unsafe path in {archive}: {entry.filename}")
            if entry.is_dir() or path.name in {"_headers", "_redirects", "theme.json", "sitocal-theme.json"} or "sitocal" in path.parts:
                continue
            target = destination.joinpath(*path.parts)
            if target in seen:
                raise ValueError(f"Duplicate path in {archive}: {path}")
            seen.add(target)
            if entry.file_size > 25 * 1024 * 1024:
                raise ValueError(f"Asset exceeds the Pages size limit: {path}")
            target.parent.mkdir(parents=True, exist_ok=True)
            data = package.read(entry)
            if path.suffix.lower() in {".html", ".css"}:
                content = prefix_css(data.decode("utf-8-sig"), slug, path.suffix.lower() == ".html")
                if path.suffix.lower() == ".html":
                    content = re.sub(r'''(\b(?:href|src|poster)\s*=\s*['"])(?:\./)?(assets/)''', rf"\g<1>/{slug}/\g<2>", content)
                    content = ATTRIBUTE_PATH.sub(rf"\g<1>/{slug}/", content)
                data = content.encode("utf-8")
            target.write_bytes(data)
    if not (destination / "index.html").is_file():
        raise ValueError(f"Missing homepage for {slug}")


def validate_assets(output):
    missing = set()
    # Resolve repeated navigation and image references against one file inventory.
    # Large directories otherwise repeat millions of filesystem probes.
    files = {path.relative_to(output).as_posix() for path in output.rglob("*") if path.is_file()}
    checked_links = set()
    class InlineStyles(HTMLParser):
        def __init__(self):
            super().__init__()
            self.styles = []
            self.in_style = False
        def handle_starttag(self, tag, attrs):
            self.in_style = tag == 'style' or self.in_style
            if dict(attrs).get('style'):
                self.styles.append(dict(attrs)['style'])
        def handle_endtag(self, tag):
            if tag == 'style':
                self.in_style = False
        def handle_data(self, data):
            if self.in_style:
                self.styles.append(data)
    for file in output.rglob("*.html"):
        content = file.read_text(encoding="utf-8")
        parser = InlineStyles()
        if CSS_URL.search(html.unescape(content)):
            parser.feed(content)
        for style in parser.styles:
            for match in CSS_URL.finditer(style):
                value = match[1].strip().strip('"\'')
                if value.startswith(('data:', '#', 'http:', 'https:', '//')):
                    continue
                path = posixpath.normpath('/' + unquote(urlsplit(urljoin('/' + file.relative_to(output).as_posix(), value)).path)).lstrip('/')
                if path not in files:
                    missing.add(value + ' in ' + file.relative_to(output).as_posix())
        for value in STATIC_LINK.findall(content):
            if value in checked_links:
                continue
            checked_links.add(value)
            path = posixpath.normpath('/' + unquote(urlsplit(html.unescape(value)).path)).lstrip("/")
            if not any(item in files for item in (path, (path.rstrip('/') + "/index.html").lstrip('/'), path + ".html")):
                missing.add(value)
    if missing:
        raise ValueError("Missing paths: " + ", ".join(sorted(missing)[:25]))
    css_urls = re.compile(r"""url\(\s*(?:"([^"]*)"|'([^']*)'|([^\s)]+))\s*\)""", re.I)
    for file in output.rglob("*.css"):
        for match in css_urls.finditer(file.read_text(encoding="utf-8")):
            value = next(part for part in match.groups() if part is not None)
            if value.startswith(("data:", "#", "http:", "https:", "//")):
                continue
            path = posixpath.normpath('/' + unquote(urlsplit(urljoin("/" + file.relative_to(output).as_posix(), value)).path)).lstrip("/")
            if path not in files:
                missing.add(value + " in " + file.relative_to(output).as_posix())
    if missing:
        raise ValueError("Missing CSS assets: " + ", ".join(sorted(missing)[:25]))
    count = len(files)
    if count > 20_000:
        raise ValueError(f"{count} files exceed the configured Pages deployment limit")
    return count


class ThemePhotos(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []

    def handle_starttag(self, tag, attributes):
        if tag == "img":
            src = dict(attributes).get("src") or ""
            if "/assets/pexels/" in src:
                self.paths.append(src)


def theme_card(slug, archive, output):
    name = slug.replace("-", " ").title()
    category = ""
    version = ""
    with ZipFile(archive) as package:
        metadata_path = next((entry for entry in package.namelist()
                              if PurePosixPath(entry) == PurePosixPath("theme.json")), None)
        if metadata_path:
            metadata = json.loads(package.read(metadata_path))
            name = metadata.get("name") or name
            category = metadata.get("category") or ""
            version = metadata.get("version") or ""
    parser = ThemePhotos()
    parser.feed((output / slug / "index.html").read_text(encoding="utf-8"))
    photo = f"/{slug}/assets/preview.jpg" if (output / slug / "assets/preview.jpg").is_file() else next((path for path in parser.paths if path.startswith(f"/{slug}/")
                  and (output / unquote(urlsplit(path).path).lstrip("/")).is_file()), "")
    rendered_preview = output / "previews" / f"{slug}.jpg"
    preview_manifest = output / "previews" / "index.json"
    preview_record = json.loads(preview_manifest.read_text(encoding="utf-8")).get(slug, {}) if preview_manifest.is_file() else {}
    if rendered_preview.is_file() and preview_record.get("version") == version:
        photo = f"/previews/{slug}.jpg"
        version = hashlib.sha256(rendered_preview.read_bytes()).hexdigest()[:16]
    photo_url = photo + ("?v=" + str(version) if photo and version else "")
    image = f'<img src="{html.escape(photo_url)}" alt="" loading="lazy" decoding="async">' if photo else ""
    label = f'<span class="category">{html.escape(category)}</span>' if category else ""
    return (f'<li class="card" data-preview="/{slug}/"><div class="image">{image}'
            '<div class="preview-window"></div><span class="section-number" hidden>01</span></div>'
            f'<div class="details"><div>{label}<span class="section-name" hidden></span>'
            f'<h2>{html.escape(name)}</h2></div></div><div class="actions">'
            '<button type="button" data-full>Full screen</button>'
            f'<a href="/{slug}/" target="_blank" rel="noopener">Live demo</a>'
            f'<a class="select" href="https://app.sitelocal.cc/create-website?theme={slug}">Select</a>'
            '</div></li>')



def gallery_document(template, cards):
    """Version only gallery-owned chrome assets; theme documents stay untouched."""
    document = template.read_text(encoding="utf-8-sig").replace("<!-- THEME_CARDS -->", cards)
    for name in ("sitelocal-gallery.css", "font-inter.css", "theme-preview.js"):
        version = hashlib.sha256(template.with_name(name).read_bytes()).hexdigest()[:16]
        document = document.replace(f'"/{name}"', f'"/{name}?v={version}"')
    return document


def build(repo, output, minimum):
    releases = latest_releases(repo)
    if len(releases) < minimum:
        raise ValueError(f"Found {len(releases)} themes, expected at least {minimum}")
    output.mkdir(parents=True)
    template = Path(__file__).resolve().parents[1] / "pages" / "index.html"
    for preview in sorted(template.with_name("previews").glob("*.jpg")):
        (output / "previews").mkdir(exist_ok=True)
        shutil.copyfile(preview, output / "previews" / preview.name)
    preview_manifest = template.with_name("previews") / "index.json"
    if preview_manifest.is_file():
        (output / "previews").mkdir(exist_ok=True)
        shutil.copyfile(preview_manifest, output / "previews" / "index.json")
    for slug, (_, archive) in sorted(releases.items()):
        unpack_theme(archive, slug, output)
    cards = "\n".join(theme_card(slug, archive, output)
                      for slug, (_, archive) in sorted(releases.items()))
    index = gallery_document(template, cards)
    (output / "index.html").write_text(index, encoding="utf-8")
    (output / "theme-preview.js").write_bytes(template.with_name("theme-preview.js").read_bytes())
    for name in ("font-inter.css", "FONT-LICENSE-INTER.txt", "sitelocal-gallery.css", "sitelocal-logo.svg", "sitelocal-icon.svg"):
        (output / name).write_bytes(template.with_name(name).read_bytes())
    (output / "_headers").write_text(
        "/*\n  X-Robots-Tag: noindex, follow\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n", encoding="utf-8")
    (output / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
    print(f"Validated {len(releases)} themes and {validate_assets(output)} files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--minimum-themes", type=int, default=29)
    args = parser.parse_args()
    build(args.repo, args.output, args.minimum_themes)
