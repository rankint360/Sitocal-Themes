# Carrygrove Roomplan 1.5.0

Walnut-and-apricot room-planning studio: warm paper surfaces, a floor-plan illustration, softly squared photo mats and room-by-room packing guidance.

## Deployment

Extract `carrygrove-roomplan-netlify-deploy-v1.5.0.zip`. Deploy the extracted directory containing index.html to Cloudflare Pages, Netlify or another static host. Keep all assets and nested paths. The SiteLocal shared Pages workflow detects this versioned ZIP automatically when pushed to main.

The editable ZIP contains the complete reviewed static source in source/, screenshots in previews/ and page-by-page audit evidence in audit/. Historical versioned releases in GitHub remain unchanged. No build dependencies are required for this portable source. Serve it over HTTP for local testing.

## SEO and editing

Every content page has title/description/canonical/social/schema metadata. sitemap.xml, robots.txt, llms.txt, llms-full.txt and the /site-map/ visitor directory cover the content pages. Error/design-preview pages remain noindex and are excluded from the XML sitemap. seo-pages.json is the route and metadata inventory.

For production, configure a real domain and indexing preference in the SiteLocal editor, or run `node configure-seo.mjs --site-url https://your-business.com --indexable true` in source/. Demo previews remain noindex. SEO-GUIDE.md explains setup. Review all sample business claims, contact details, prices, reviews and legal copy before publication. Forms, bookings, calls and payments remain disconnected demonstrations.

## Variation prompts

1. Create a clay-and-cream moving planner with room diagrams, labeled packing photography and an accessible preparation checklist. Preserve every editable service and location route, accessible navigation, disconnected demonstration forms and complete SEO exports.
2. Create a slate-and-soft-yellow relocation workbook with numbered move stages, loading photographs and clear household planning cards. Preserve every editable service and location route, accessible navigation, disconnected demonstration forms and complete SEO exports.
