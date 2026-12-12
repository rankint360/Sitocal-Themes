# Havenlift Residential 1.1.0

Navy-and-burnished-orange residential project book: broad home photography, softly cut photo corners, legible inspection notes and an interactive visual checklist.

## Deployment

Extract `havenlift-residential-netlify-deploy-v1.1.0.zip`. Deploy the extracted directory containing index.html to Cloudflare Pages, Netlify or another static host. Keep all assets and nested paths. The SiteLocal shared Pages workflow detects this versioned ZIP automatically when pushed to main.

The editable ZIP contains the complete reviewed static source in source/, screenshots in previews/ and page-by-page audit evidence in audit/. Historical versioned releases in GitHub remain unchanged. No build dependencies are required for this portable source. Serve it over HTTP for local testing.

## SEO and editing

Every content page has title/description/canonical/social/schema metadata. sitemap.xml, robots.txt, llms.txt, llms-full.txt and the /site-map/ visitor directory cover the content pages. Error/design-preview pages remain noindex and are excluded from the XML sitemap. seo-pages.json is the route and metadata inventory.

For production, configure a real domain and indexing preference in the SiteLocal editor, or run `node configure-seo.mjs --site-url https://your-business.com --indexable true` in source/. Demo previews remain noindex. SEO-GUIDE.md explains setup. Review all sample business claims, contact details, prices, reviews and legal copy before publication. Forms, bookings, calls and payments remain disconnected demonstrations.

## Variation prompts

1. Create a warm navy-and-rust residential garage-door theme with full-width architectural photographs, a homeowner preparation checklist and a project comparison gallery. Preserve every editable page, SEO settings and portable exports.
2. Create a chalk-and-slate garage-door renovation variation with split project photographs, brass hardware details and a clear service-visit timeline. Keep accessible native controls and disconnected demonstration forms.
