# Palmetto Ledger Steward 1.4.1

Mulberry-and-linen property pest ledger: a useful observation diagram, quiet serif headings, squared photo plates and a clear preparation journal for shared properties.

## Deployment

Extract `palmetto-ledger-steward-netlify-deploy-v1.4.1.zip`. Deploy the extracted directory containing index.html to Cloudflare Pages, Netlify or another static host. Keep all assets and nested paths. The SiteLocal shared Pages workflow detects this versioned ZIP automatically when pushed to main.

The editable ZIP contains the complete reviewed static source in source/, screenshots in previews/ and page-by-page audit evidence in audit/. Historical versioned releases in GitHub remain unchanged. No build dependencies are required for this portable source. Serve it over HTTP for local testing.

## SEO and editing

Every content page has title/description/canonical/social/schema metadata. sitemap.xml, robots.txt, llms.txt, llms-full.txt and the /site-map/ visitor directory cover the content pages. Error/design-preview pages remain noindex and are excluded from the XML sitemap. seo-pages.json is the route and metadata inventory.

For production, configure a real domain and indexing preference in the SiteLocal editor, or run `node configure-seo.mjs --site-url https://your-business.com --indexable true` in source/. Demo previews remain noindex. SEO-GUIDE.md explains setup. Review all sample business claims, contact details, prices, reviews and legal copy before publication. Forms, bookings, calls and payments remain disconnected demonstrations.

## Variation prompts

1. Create a mulberry-and-linen pest-care theme for property managers, with an observation ledger, clear shared-space preparation notes and relevant treatment photographs. Retain complete page editing and SEO exports.
2. Create a warm-white and dark-sage property-prevention variation with seasonal checklists, architectural photographs and a restrained inspection timeline. Keep accessible native menus and offline demonstration forms.
