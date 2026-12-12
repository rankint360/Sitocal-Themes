# Jetbrook 1.5.1

Marine-blue and warm-sand drain-service notebook: documentary drain photographs, straight service rules, numbered inspection steps and wide inset image frames.

## Deployment

Extract `jetbrook-netlify-deploy-v1.5.1.zip`. Deploy the extracted directory containing index.html to Cloudflare Pages, Netlify or another static host. Keep all assets and nested paths. The SiteLocal shared Pages workflow detects this versioned ZIP automatically when pushed to main.

The editable ZIP contains the complete reviewed static source in source/, screenshots in previews/ and page-by-page audit evidence in audit/. Historical versioned releases in GitHub remain unchanged. No build dependencies are required for this portable source. Serve it over HTTP for local testing.

## SEO and editing

Every content page has title/description/canonical/social/schema metadata. sitemap.xml, robots.txt, llms.txt, llms-full.txt and the /site-map/ visitor directory cover the content pages. Error/design-preview pages remain noindex and are excluded from the XML sitemap. seo-pages.json is the route and metadata inventory.

For production, configure a real domain and indexing preference in the SiteLocal editor, or run `node configure-seo.mjs --site-url https://your-business.com --indexable true` in source/. Demo previews remain noindex. SEO-GUIDE.md explains setup. Review all sample business claims, contact details, prices, reviews and legal copy before publication. Forms, bookings, calls and payments remain disconnected demonstrations.

## Variation prompts

1. Create a sand-and-marine drain-care theme with inspection-first service rows, exposed-pipe photography and an illustrated preparation journal. Keep every editable page, configurable SEO and offline demo interactions.
2. Create a dark blue-and-burnished-gold commercial drain theme focused on grease traps, inspection reports and maintenance planning. Use wide documentary photographs, restrained hover effects and portable ZIP exports.
