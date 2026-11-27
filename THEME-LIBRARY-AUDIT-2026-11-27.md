# Theme library audit — 27 November 2026

Audited all 35 live themes, plus both Site Builder galleries. Kept the existing theme names and designs.

## Findings and fixes

- Nine themes used browser-generated Tailwind CSS. Script-disabled draft previews and exported ZIPs lost their utility layout. Bundled a compiled stylesheet from the classes across every page, removed the runtime compiler dependency, and verified the exports in Chromium.
- Carrygrove Moving and Carrygrove Roomplan had default figure side margins that clipped the mobile about photograph. Removed those margins.
- CivicBastion Routebook had a minimum-content CTA grid width that clipped text and its photograph on mobile. Allowed the track and children to shrink.
- Jetbrook and Jetbrook Linecheck referenced two absent background photographs each. Repointed them to their bundled related photographs.
- Public hover iframes assumed a fixed 700px height despite being scaled into a shorter card viewport. Calculated the iframe height from the actual viewport, adjusted the scroll endpoint, and waited for image/font layout before starting. Captions in both public and builder cards now reserve space and clamp long section labels.
- Added CSS URL validation and two regression tests to the Pages assembler.

## Coverage and evidence

- All 35 live homepages rendered at 1366px and 390px widths; no broken homepage images.
- Crawled 1,033 live theme pages and 1,188 distinct referenced assets; every request succeeded and no page fell back to the library index. Four CSS image references were missing before the Jetbrook fixes. Inline SVG filter fragments are not missing files.
- Browser-rendered all 34 HTML-library exports at desktop/mobile widths; ClearFlow uses its separate portable-document import/export test. Saved H1 edits were checked on each homepage and an inner page where present.
- Both Site Builder galleries: all 47 Design & Branding cards and 35 Customize a Theme cards loaded, scrolled, reset and retained stable card heights.
- All 35 repaired public scrolling cards loaded, moved and matched the scaled iframe height to their preview viewport.
- npm run check and all 116 Node tests passed. Two Python CSS-asset validation tests passed.
- Complete shared Pages build: 35 themes and 2,260 files, including all referenced local CSS background/font/image assets.

## Release details

14 affected themes receive v1.4.0 deployment and complete editable-source ZIPs. Unaffected release archives remain unchanged. The platform bundles the identical deployment bytes and updates catalog versions. Refreshed the three corrected layout screenshots and section metadata.

Authenticated builder checks used disposable local fixture accounts, not customer accounts. Live checks cover the public theme library and platform assets. Deployment verification is recorded in the platform status and build register after publishing.

## Deployment verification

Both code changes were pushed to the designated main branches. The Cloudflare workflow completed successfully. All 14 updated theme fixes were confirmed on their live URLs, the library still has 35 cards, and all 35 deployed scrolling cards became ready and moved. Corrected platform caption CSS and all three replacement mockup images were confirmed live, byte-for-byte for the images. The newer platform crawl and marketing changes were preserved and included in the final 116-test run.
