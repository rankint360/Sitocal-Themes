"""Check current releases for repeated primary homepage photograph bytes."""
import argparse,hashlib,json,re,html
from pathlib import Path,PurePosixPath
from urllib.parse import urlsplit,unquote
from zipfile import ZipFile
from build_pages import latest_releases

def audit(repo):
    rows=[];groups={}
    for slug,(_,file) in sorted(latest_releases(repo).items()):
        with ZipFile(file) as archive:
            names=set(archive.namelist());text=archive.read('index.html').decode('utf-8-sig');seen=set();photos=[]
            curated=set()
            if 'assets/photo-refresh.json' in names:
                curated={row['file'] for row in json.loads(archive.read('assets/photo-refresh.json'))['images']}
            paths=re.findall(r'''(?:src\s*=\s*["']|url\(\s*["']?)([^"'\s)>]+)''',text,re.I)
            for value in paths:
                path=unquote(urlsplit(html.unescape(value)).path).lstrip('/').removeprefix('./')
                if path not in names or PurePosixPath(path).suffix.lower() not in ['.webp','.jpg','.jpeg','.png'] or 'preview' in path:continue
                if archive.getinfo(path).file_size<=18000 and path not in curated:continue
                sha=hashlib.sha256(archive.read(path)).hexdigest()
                if sha in seen:continue
                seen.add(sha);photos.append({'path':path,'sha256':sha})
                if len(photos)==3:break
            for photo in photos:groups.setdefault(photo['sha256'],[]).append({'theme':slug,'path':photo['path']})
            rows.append({'theme':slug,'release':file.name,'primaryPhotos':photos})
    duplicates=[{'sha256':sha,'uses':uses} for sha,uses in groups.items() if len(uses)>1]
    return {'themes':len(rows),'scope':'First three distinct homepage photo assets: images over 18KB or explicitly curated in assets/photo-refresh.json. Byte-identical comparison; archived and supporting images excluded.','duplicateGroups':len(duplicates),'duplicates':duplicates,'results':rows}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--repo',type=Path,default=Path('.'));parser.add_argument('--output',type=Path);parser.add_argument('--strict',action='store_true');args=parser.parse_args()
    result=audit(args.repo)
    if args.output:args.output.write_text(json.dumps(result,indent=2),encoding='utf8')
    print('Primary photograph audit:',result['themes'],'themes,',result['duplicateGroups'],'duplicate groups')
    if args.strict and result['duplicateGroups']:raise SystemExit(1)
