## Photography and Builder release delivered — 2026-12-12

Counts: **48 public library themes**, plus **12 Builder-only designs**; **60 choices in Customize a Theme and Step 6**. Built-ins were not added to the public library.

Delivered 67 replacement Pexels photographs across 32 themes, updated alt text across 798 pages, and refreshed all 60 scrolling mockups after painting every section. Related supporting stock photographs can still repeat; the first three primary photo selections have zero byte-identical collision groups across current library releases. Existing package versions remain available for saved projects.

The live library has a centered pill, heading and intro, with an upper-right **Build Dream Website with SiteLocal** button to https://sitelocal.cc/. Version-bound library snapshots fall back to the packaged image for newer releases; Builder snapshots use content-hash revisions and uncached metadata. Fixed both Jetbrook portrait layouts and six invalid local preload paths.

Verification: all 12 built-in designs passed actual heading/SEO editing, draft preview, save/reload, saved preview and ZIP checks on disposable local data. Refreshed themes passed 1,049 HTML-page audits, 3,147 responsive checks and 997 editable-page saved/export checks. All 120 Builder cards passed local loading/scrolling checks. Authenticated live selectors and their current images were verified after deployment. No paid generation or customer-site edits were used.

Local check and 258 tests passed. The first publication CI attempt stopped before pushing because a media-test cancellation/recovery fixture timed out; the fixture now waits for cancellation before recovery. The corrected publication passed all 258 tests and clean source packaging. Six gallery validation tests and Cloudflare assembly of 48 themes / 8,603 files passed. Live checks matched all 115 library photos/snapshots and all 60 Builder snapshots with the current uncached index.

Publication commits, workflow runs, live checks and authenticated-selector evidence are in docs/PHOTO-REFRESH-DELIVERY.json. Platform changes go only to rankint360/SITOCAL; theme/gallery changes go only to rankint360/Sitocal-Themes.

Next: use either Builder entry point to customize a design; the completed workflow checks are repeatable through tests/portable-browser.mjs. Existing projects retain their saved theme version unless deliberately upgraded.

## Deploy a theme

Download its `*-netlify-deploy-*.zip`, extract it, and upload the extracted directory containing `index.html` to Netlify. The ZIP is already built. For repository-based development, extract the source ZIP and follow that theme's README.

All forms are demos. No forms, bookings, or payments are connected. Hosted preview URLs and screenshots are pending; this repository does not claim completed visual QA or native Sitocal compatibility. See individual guides for verification and importer limitations.

## Future themes and releases

Keep one top-level folder per theme. Preserve older versioned ZIPs when adding a new release; update the theme guide, checksum file and this catalog. Store future preview screenshots in `<Theme>/previews/` and link verified live preview URLs from its README. Do not commit credentials, customer data, build caches or dependencies. These are versioned artifact files, not GitHub Release objects.
