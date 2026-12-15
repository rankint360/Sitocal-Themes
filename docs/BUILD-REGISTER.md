# Live Gallery Design Audit — 2026-12-15

Checked gallery chrome on desktop/mobile and opened a real theme preview. Replaced 96vw modal sizing with scrollbar-aware percentage widths: live 390px dialog x14/width347/right361; live 320px dialog x14/width277/right291. Both have zero internal overflow and working open/close controls. All 48 cards and customer theme designs remain intact.

Returning-browser QA found stale unversioned CSS. Build output now fingerprints gallery CSS, font CSS and preview JavaScript. The initial versioning change omitted a closing attribute quote; final live CUA caught it, and correction b305538cf26861f729f17862032fff6934149c55 fixes it. A strengthened regression parses generated HTML and validates all three complete asset URLs, plus cache invalidation on CSS changes and stable unchanged font/theme links. Local generated markup and corrected production behavior were verified.

Validation: gallery tests 7/7 passed; full Cloudflare theme build/validation/deployment succeeded. Final CDN asset hashes and quoted HTML asset links passed, then live CUA confirmed actual preview geometry and functionality. Local QA cards/fixture files are excluded from publication. Platform counterpart: rankint360/SITOCAL, runtime 6201d70cdaa62da143c21808bcc14a6a8649eb8f; comprehensive route/verification records live there.

---
# Reference-Style Gallery Chrome — 2026-12-14

Updated gallery chrome to match the approved SiteLocal homepage and platform rollout: cobalt/cyan/navy palette, Inter 750 typography, pale blue canvas, 22px cards, rounded actions and blur-backed preview dialogs. Added self-contained local Inter CSS and its SIL OFL license to the static build copy list. Theme ZIPs, websites, thumbnails, preview behavior and selection handoff are unchanged.

Validation: scripts/test_build_pages.py passed 6/6; build_pages.py compiled. CUA inspected the isolated gallery shell at 1440px and 320px, with no document overflow. The six labeled local placeholder cards are QA fixtures only and are not published. A complete gallery rebuild requires the release archives available in Cloudflare's checkout; those archives were not duplicated into this isolated source workspace.

Published gallery runtime 7879af6fc3dd445a2d333ed03487bc86a473a25e to main. Cloudflare deployment succeeded; live stylesheet and font returned HTTP 200 and exact SHA-256 matches. Live CUA confirmed all 48 actual theme cards and Inter typography.
