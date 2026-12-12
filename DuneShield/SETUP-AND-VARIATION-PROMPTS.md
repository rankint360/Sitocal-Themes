# DuneShield 1.4.0

Pine-and-apricot property pest journal: a photographic inspection masthead, warm paper panels, small numbered planning notes and asymmetric documentary photo frames.

## Deployment

Extract `duneshield-netlify-deploy-v1.4.0.zip`. Deploy the extracted directory containing index.html to Cloudflare Pages, Netlify or another static host. Keep all assets and nested paths. The SiteLocal shared Pages workflow detects this versioned ZIP automatically when pushed to main.

The editable ZIP contains the complete reviewed static source in source/, screenshots in previews/ and page-by-page audit evidence in audit/. Historical versioned releases in GitHub remain unchanged. No build dependencies are required for this portable source. Serve it over HTTP for local testing.

## SEO and editing

Every content page has title/description/canonical/social/schema metadata. sitemap.xml, robots.txt, llms.txt, llms-full.txt and the /site-map/ visitor directory cover the content pages. Error/design-preview pages remain noindex and are excluded from the XML sitemap. seo-pages.json is the route and metadata inventory.

For production, configure a real domain and indexing preference in the SiteLocal editor, or run `node configure-seo.mjs --site-url https://your-business.com --indexable true` in source/. Demo previews remain noindex. SEO-GUIDE.md explains setup. Review all sample business claims, contact details, prices, reviews and legal copy before publication. Forms, bookings, calls and payments remain disconnected demonstrations.

## Variation prompts

1. Create a lighter coastal pest-inspection theme with ivory, clay and deep pine, close-up pest photography and a property-preparation journal. Preserve all editable pages, accessible navigation, configurable SEO and disconnected enquiries.
2. Create a dark olive-and-cream pest-management variation focused on building managers, observation logs and follow-up visits. Use a distinct split-photo layout and restrained motion; retain complete page editing and portable ZIP exports.
