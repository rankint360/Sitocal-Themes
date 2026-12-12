# CivicBastion Routebook — SEO and publishing

The preview is a disconnected demonstration, so indexing is disabled. Each content page has its own title, description, canonical URL, social-sharing metadata and WebPage/BreadcrumbList data. No ratings or credentials are invented.

Before business publication, replace sample copy, prices, reviews, qualifications and contact details. From this source directory, run:

```powershell
node configure-seo.mjs --site-url https://your-business.com --indexable true
```

The command regenerates metadata, sitemap.xml, robots.txt, llms.txt, llms-full.txt and seo.json for your domain. Use --indexable false for a staging site. No accounts, network services or build dependencies are required. If pages change, update seo-pages.json and run the command again. The full route inventory is in seo-pages.json. The visitor directory is /site-map/.

In SiteLocal, use the editor's website address/indexing controls before exporting for production. Saved page titles/descriptions also update social metadata and the sitemap/page directory in exports. Demo forms and calls remain disconnected until you wire them yourself.

llms.txt supplies a concise page guide and llms-full.txt is the complete linked page index. These files are discovery aids; search engines decide what to crawl and show.

Check the deployed sitemap and canonical URLs, confirm important pages load on mobile, verify business facts and connect your preferred search console after launch. Keep demo legal copy under review.

Design direction: Plum-and-peach urban property routebook: strong map-like headers, serif planning sections, neatly matted photographs and clear inspection routes instead of a red dispatch aesthetic.
