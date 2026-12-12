// Shared, dependency-free SEO output for reviewed static themes and customer exports.
export const escapeHtml = s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const json = v=>JSON.stringify(v).replace(/</g,'\\u003c').replace(/\u2028/g,'\\u2028').replace(/\u2029/g,'\\u2029');
const attr = (tag,name)=>tag.match(new RegExp('\\b'+name+'\\s*=\\s*(["\\x27])(.*?)\\1','i'))?.[2];
export function seoSettings(raw={}) {
  if(!raw||typeof raw!=='object'||Array.isArray(raw))throw Error('Invalid SEO settings');
  if(raw.indexable!==undefined&&typeof raw.indexable!=='boolean')throw Error('Invalid indexing preference');
  const siteUrl=String(raw.siteUrl||'').trim();
  if(siteUrl.length>2048)throw Error('Invalid website address: maximum 2048 characters');
  let base='';
  if(siteUrl){
    let u;try{u=new URL(siteUrl);}catch{throw Error('Enter a full website address, such as https://your-business.com');}
    if(!['https:','http:'].includes(u.protocol)||u.username||u.password||u.search||u.hash)throw Error('Website address must be HTTP(S), without credentials, query or fragment');
    base=u.href.replace(/\/+$/,'');
  }
  const indexable=raw.indexable===true;
  if(indexable&&(!base||!base.startsWith('https://')||/\.(invalid|test|example|localhost)$|^localhost$/i.test(new URL(base).hostname)))throw Error('Invalid indexing choice: configure a real HTTPS business domain first');
  return {siteUrl:base,indexable};
}
export function absolutePage(route,settings,placeholder=false){
  const base=settings.siteUrl||(placeholder?'https://example.invalid':'');
  return base?base+'/'+String(route).replace(/^\/+/, ''):route;
}
function assetUrl(src,page,settings){
  if(!src)return '';
  if(/^https?:\/\//i.test(src))return src;
  if(!settings.siteUrl)return src;
  return src.startsWith('/')?settings.siteUrl+src:new URL(src,absolutePage(page.route,settings)).href;
}
export function applyPageSeo(html,page,config={}, {preview=false}={}) {
  const settings=seoSettings(config),title=String(page.title||config.name||'Website'),description=String(page.description||'');
  const canonical=absolutePage(page.route,settings),crawl=settings.indexable&&page.indexable!==false&&!preview;
  const image=assetUrl(page.image,page,settings);
  // Replace stale source-business SEO and previous generated output, preserving style/runtime tags.
  html=html.replace(/<!-- site-local-seo:start -->[\s\S]*?<!-- site-local-seo:end -->\s*/gi,'')
    .replace(/<script\b(?=[^>]*\btype\s*=\s*["']application\/ld\+json["'])[^>]*>[\s\S]*?<\/script\s*>/gi,'')
    .replace(/<title\b[^>]*>[\s\S]*?<\/title\s*>/gi,'')
    .replace(/<(?:meta|link)\b[^>]*>/gi,tag=>{
      const name=(attr(tag,'name')||attr(tag,'property')||'').toLowerCase(),rel=(attr(tag,'rel')||'').toLowerCase();
      return ['description','robots','googlebot'].includes(name)||/^(?:og:|twitter:)/.test(name)||rel==='canonical'||rel==='describedby'?'':tag;
    });
  const crumbs=page.breadcrumbs||[];
  const graph=[{'@type':'WebSite','@id':(settings.siteUrl||'')+'/#website',name:config.name||title,...(settings.siteUrl?{url:settings.siteUrl+'/'}:{})},
    {'@type':'WebPage','@id':canonical+'#webpage',name:title,description,url:canonical,isPartOf:{'@id':(settings.siteUrl||'')+'/#website'},inLanguage:config.language||'en',...(image?{primaryImageOfPage:{'@type':'ImageObject',url:image}}:{})}];
  if(crumbs.length>1)graph.push({'@type':'BreadcrumbList',itemListElement:crumbs.map((c,i)=>({'@type':'ListItem',position:i+1,name:c.name,item:absolutePage(c.route,settings)}))});
  const tags='<!-- site-local-seo:start -->\n<title>'+escapeHtml(title)+'</title>\n<meta name="description" content="'+escapeHtml(description)+'">\n<meta name="robots" content="'+(crawl?'index,follow,max-image-preview:large':'noindex,follow')+'">\n<link rel="canonical" href="'+escapeHtml(canonical)+'">\n<link rel="describedby" href="'+escapeHtml(absolutePage('/llms.txt',settings))+'">\n'
    +'<meta property="og:type" content="website"><meta property="og:site_name" content="'+escapeHtml(config.name||title)+'"><meta property="og:title" content="'+escapeHtml(title)+'"><meta property="og:description" content="'+escapeHtml(description)+'"><meta property="og:url" content="'+escapeHtml(canonical)+'">'
    +(image?'<meta property="og:image" content="'+escapeHtml(image)+'"><meta property="og:image:alt" content="'+escapeHtml(page.imageAlt||title)+'">':'')
    +'<meta name="twitter:card" content="'+(image?'summary_large_image':'summary')+'"><meta name="twitter:title" content="'+escapeHtml(title)+'"><meta name="twitter:description" content="'+escapeHtml(description)+'">'
    +(image?'<meta name="twitter:image" content="'+escapeHtml(image)+'">':'')
    +'<script type="application/ld+json">'+json({'@context':'https://schema.org','@graph':graph})+'</script>\n<!-- site-local-seo:end -->\n';
  if(!/<head\b/i.test(html))throw Error('Page is missing its HTML head');
  return html.replace(/<\/head\s*>/i,tags+'</head>');
}
export function seoFiles(pages,config={}) {
  const settings=seoSettings(config),active=pages.filter(p=>p.indexable!==false),base=settings.siteUrl||'https://example.invalid';
  const sitemap='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+active.map(p=>'  <url><loc>'+escapeHtml(absolutePage(p.route,settings,true))+'</loc></url>').join('\n')+'\n</urlset>\n';
  const label=p=>String(p.title||p.route).replace(/[\[\]\r\n]/g,' ').trim();
  const preferred=active.filter(p=>p.route==='/'||/^(?:\/(?:about(?:-us)?|services|contact(?:-us)?|locations|emergency-dentist|site-map)\/)$/i.test(p.route)).slice(0,12);
  const llms='# '+(config.name||'Business website')+'\n\n> '+(config.description||'Website information and page directory.')+'\n\n'+(settings.indexable?'Use the linked pages for current business information.':'This is a theme demonstration. Business information and claims are examples; forms and transactions are disconnected.')+'\n\n## Main pages\n'+preferred.map(p=>'- ['+label(p)+']('+absolutePage(p.route,settings,true)+')').join('\n')+'\n\n## Complete directory\n- [Complete page index]('+base+'/llms-full.txt): every public content page.\n- [XML sitemap]('+base+'/sitemap.xml)\n';
  const full='# '+(config.name||'Website')+' — complete page directory\n\nThis file is a complete linked page index, not a transcript of page content.\n\n'+active.map(p=>'- ['+label(p)+']('+absolutePage(p.route,settings,true)+')'+(p.description?': '+String(p.description).replace(/[\r\n]/g,' '):'')).join('\n')+'\n';
  return {'sitemap.xml':sitemap,'robots.txt':'User-agent: *\nAllow: /\n\nSitemap: '+base+'/sitemap.xml\n','llms.txt':llms,'llms-full.txt':full,'seo.json':JSON.stringify({...config,...settings},null,2)+'\n','seo-pages.json':JSON.stringify(pages,null,2)+'\n'};
}
