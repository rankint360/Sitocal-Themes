import {readFile,writeFile} from 'node:fs/promises';
import {resolve,sep} from 'node:path';
import {fileURLToPath} from 'node:url';
import {applyPageSeo,seoFiles,seoSettings} from './seo-tools.mjs';
const root=resolve(fileURLToPath(new URL('.',import.meta.url)));
const args=process.argv.slice(2),option=name=>{const i=args.indexOf(name);return i<0?undefined:args[i+1]};
const config=JSON.parse(await readFile(resolve(root,'seo.json'),'utf8'));
if(option('--site-url')!==undefined)config.siteUrl=option('--site-url');
if(option('--indexable')!==undefined){if(!['true','false'].includes(option('--indexable')))throw Error('Use --indexable true or false');config.indexable=option('--indexable')==='true';}
Object.assign(config,seoSettings(config));
const pages=JSON.parse(await readFile(resolve(root,'seo-pages.json'),'utf8'));
for(const page of pages){const file=resolve(root,page.file);if(!file.startsWith(root+sep)||!file.endsWith('.html'))throw Error('Unsafe page path');await writeFile(file,applyPageSeo(await readFile(file,'utf8'),page,config));}
for(const [name,content] of Object.entries(seoFiles(pages,config)))await writeFile(resolve(root,name),content);
console.log('Configured '+pages.length+' pages for '+(config.siteUrl||'an unset domain')+'; indexing '+(config.indexable?'enabled':'disabled')+'.');
