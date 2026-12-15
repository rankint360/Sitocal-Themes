# Live Gallery Design Audit — 2026-12-15

Checked the live gallery shell on desktop/mobile and opened a real full-screen theme preview. Corrected modal width from 96vw to scrollbar-aware percentage sizing: 14px horizontal gutters at 390px and 320px, with no internal overflow. Production template packages, card inventory and iframe designs are unchanged.

Validation: Python build/asset fixtures 6/6 passed. CUA local dialog measured x14/width347 at 390 and x14/width277 at 320; 44px Close button retained. Local QA cards/preview are excluded from publication. First CSS update published to main; CDN hash verified. Returning-browser verification found stale unversioned gallery CSS despite the CDN serving the new file. The static build now appends content-derived versions to gallery CSS, font CSS and preview JavaScript URLs. A regression fixture confirms changed CSS gets a new URL while theme links and unchanged font versions remain stable. Gallery tests now pass 7/7.

Pending: publish cache-versioning update and confirm the rendered live modal uses the new CSS.

---
# Reference-Style Gallery Chrome — 2026-12-14

Updated gallery chrome to match the approved SiteLocal homepage and platform rollout: cobalt/cyan/navy palette, Inter 750 typography, pale blue canvas, 22px cards, rounded actions and blur-backed preview dialogs. Added self-contained local Inter CSS and its SIL OFL license to the static build copy list. Theme ZIPs, websites, thumbnails, preview behavior and selection handoff are unchanged.

Validation: scripts/test_build_pages.py passed 6/6; build_pages.py compiled. CUA inspected the isolated gallery shell at 1440px and 320px, with no document overflow. The six labeled local placeholder cards are QA fixtures only and are not published. A complete gallery rebuild requires the release archives available in Cloudflare's checkout; those archives were not duplicated into this isolated source workspace.

Published gallery runtime 7879af6fc3dd445a2d333ed03487bc86a473a25e to main. Cloudflare deployment succeeded; live stylesheet and font returned HTTP 200 and exact SHA-256 matches. Live CUA confirmed all 48 actual theme cards and Inter typography.
