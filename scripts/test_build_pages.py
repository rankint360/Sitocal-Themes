import importlib.util,tempfile,unittest,json
from html.parser import HTMLParser
from zipfile import ZipFile
from pathlib import Path
spec=importlib.util.spec_from_file_location('build_pages',Path(__file__).with_name('build_pages.py'))
builder=importlib.util.module_from_spec(spec);spec.loader.exec_module(builder)
class AssetValidation(unittest.TestCase):
 def test_painted_snapshot_cannot_override_a_newer_theme_release(self):
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);(root/'fixture/assets').mkdir(parents=True);(root/'previews').mkdir()
   (root/'fixture/index.html').write_text('<h1>Fixture</h1>')
   (root/'fixture/assets/preview.jpg').write_bytes(b'current release snapshot')
   (root/'previews/fixture.jpg').write_bytes(b'previous release painted snapshot')
   manifest=root/'previews/index.json';manifest.write_text(json.dumps({'fixture':{'version':'1.0.0'}}))
   archive=root/'fixture.zip'
   with ZipFile(archive,'w') as z:z.writestr('theme.json',json.dumps({'name':'Fixture','version':'1.1.0'}))
   self.assertIn('/fixture/assets/preview.jpg?v=1.1.0',builder.theme_card('fixture',archive,root))
   manifest.write_text(json.dumps({'fixture':{'version':'1.1.0'}}))
   self.assertIn('/previews/fixture.jpg?v=',builder.theme_card('fixture',archive,root))
 def test_cached_inventory_preserves_normalized_directory_and_query_links(self):
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);(root/'assets').mkdir();(root/'nested').mkdir()
   (root/'assets/photo.jpg').write_bytes(b'fixture')
   (root/'index.html').write_text('<a href="/nested/">Directory</a><img src="/assets/./photo.jpg?v=1">')
   (root/'nested/index.html').write_text('<a href="/">Home</a><img src="/assets/../assets/photo.jpg?v=2">')
   self.assertEqual(builder.validate_assets(root),3)
   (root/'assets/photo.jpg').unlink()
   with self.assertRaisesRegex(ValueError,'Missing paths'):builder.validate_assets(root)
 def test_encoded_inline_background_paths_are_prefixed_once(self):
  for quote in ['"', "'", '&quot;', '&#34;', '&#39;', '&#x22;', '&apos;', '']:
   original='url('+quote+'/assets/photo.webp'+quote+')'
   result=builder.prefix_css(original,'fixture',True)
   self.assertIn('/fixture/assets/photo.webp',result)
   self.assertEqual(builder.prefix_css(result,'fixture',True),result)
  self.assertEqual(builder.prefix_css('url(assets/photo.webp)','fixture',True),'url(/fixture/assets/photo.webp)')
  self.assertEqual(builder.prefix_css('url(images/photo.webp)','fixture',False),'url(images/photo.webp)')
 def test_missing_encoded_inline_background_is_rejected(self):
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);(root/'fixture/assets').mkdir(parents=True)
   (root/'fixture/index.html').write_text('<div style="background-image:url(&quot;/fixture/assets/photo.webp&quot;)"></div>')
   with self.assertRaisesRegex(ValueError,'Missing paths'):builder.validate_assets(root)
   (root/'fixture/assets/photo.webp').write_bytes(b'fixture')
   self.assertEqual(builder.validate_assets(root),2)
   (root/'fixture/index.html').write_text('<div style="background-image:u&#114;l&#40;/fixture/assets/missing.webp&#41;"></div>')
   with self.assertRaisesRegex(ValueError,'Missing paths'):builder.validate_assets(root)
 def test_missing_css_background_is_rejected(self):
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);(root/'assets').mkdir();(root/'assets/style.css').write_text('body{background:url("missing.jpg")}')
   with self.assertRaisesRegex(ValueError,'Missing CSS assets'):builder.validate_assets(root)
 def test_local_fragments_and_data_svg_are_supported(self):
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);(root/'assets').mkdir();(root/'assets/photo.jpg').write_bytes(b'fixture')
   (root/'assets/style.css').write_text('a{background:url(photo.jpg)}b{filter:url(#shadow)}c{background:url("data:image/svg+xml,%3Csvg%3Eurl(%23n)%3C/svg%3E")}')
   self.assertEqual(builder.validate_assets(root),2)


class GalleryAssetVersions(unittest.TestCase):
 def test_css_change_invalidates_browser_cache_without_rewriting_theme_links(self):
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);template=root/'index.html'
   template.write_text('<link href="/sitelocal-gallery.css"><link href="/font-inter.css"><script src="/theme-preview.js"></script><!-- THEME_CARDS -->')
   for name in ('sitelocal-gallery.css','font-inter.css','theme-preview.js'):
    (root/name).write_text('first fixture')
   cards='<a href="/fixture-theme/">Theme</a>'
   before=builder.gallery_document(template,cards)
   (root/'sitelocal-gallery.css').write_text('updated fixture')
   after=builder.gallery_document(template,cards)
   class ChromeLinks(HTMLParser):
    def __init__(self):
     super().__init__();self.urls=[]
    def handle_starttag(self,tag,attrs):
     for key,value in attrs:
      if key in ('href','src'):self.urls.append(value)
   parsed=ChromeLinks();parsed.feed(after)
   assets=[url for url in parsed.urls if not url.startswith('/fixture-theme/')]
   self.assertEqual(len(assets),3)
   self.assertEqual({url.split('?v=')[0] for url in assets},{'/sitelocal-gallery.css','/font-inter.css','/theme-preview.js'})
   for url in assets:
    digest=url.split('?v=')[1]
    self.assertEqual(len(digest),16)
    self.assertTrue(all(c in '0123456789abcdef' for c in digest))
   self.assertNotEqual(before,after)
   self.assertIn(cards,after)
   self.assertEqual(before.split('href="/font-inter.css?v=')[1].split('"')[0],after.split('href="/font-inter.css?v=')[1].split('"')[0])

if __name__=='__main__':unittest.main()
