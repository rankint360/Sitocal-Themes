# Carrygrove Moving 1.5.0

Deep-green and lime moving concierge: rounded project photographs, calm room-planning guidance and practical expandable checklists replace script-dependent process panels.

## Deployment

Extract `carrygrove-moving-netlify-deploy-v1.5.0.zip`. Deploy the extracted directory containing index.html to Cloudflare Pages, Netlify or another static host. Keep all assets and nested paths. The SiteLocal shared Pages workflow detects this versioned ZIP automatically when pushed to main.

The editable ZIP contains the complete reviewed static source in source/, screenshots in previews/ and page-by-page audit evidence in audit/. Historical versioned releases in GitHub remain unchanged. No build dependencies are required for this portable source. Serve it over HTTP for local testing.

## SEO and editing

Every content page has title/description/canonical/social/schema metadata. sitemap.xml, robots.txt, llms.txt, llms-full.txt and the /site-map/ visitor directory cover the content pages. Error/design-preview pages remain noindex and are excluded from the XML sitemap. seo-pages.json is the route and metadata inventory.

For production, configure a real domain and indexing preference in the SiteLocal editor, or run `node configure-seo.mjs --site-url https://your-business.com --indexable true` in source/. Demo previews remain noindex. SEO-GUIDE.md explains setup. Review all sample business claims, contact details, prices, reviews and legal copy before publication. Forms, bookings, calls and payments remain disconnected demonstrations.

## Variation prompts

1. Create a navy-and-apricot moving theme with real packing photographs, a room-by-room inventory and a clear move-day timeline. Preserve every editable service and location route, accessible navigation, disconnected demonstration forms and complete SEO exports.
2. Create an olive-and-ivory relocation journal with household photo plates, packing notes and a practical service-area directory. Preserve every editable service and location route, accessible navigation, disconnected demonstration forms and complete SEO exports.
