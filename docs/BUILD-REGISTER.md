# Reference-Style Gallery Chrome — 2026-12-14

Updated gallery chrome to match the approved SiteLocal homepage and platform rollout: cobalt/cyan/navy palette, Inter 750 typography, pale blue canvas, 22px cards, rounded actions and blur-backed preview dialogs. Added self-contained local Inter CSS and its SIL OFL license to the static build copy list. Theme ZIPs, websites, thumbnails, preview behavior and selection handoff are unchanged.

Validation: scripts/test_build_pages.py passed 6/6; build_pages.py compiled. CUA inspected the isolated gallery shell at 1440px and 320px, with no document overflow. The six labeled local placeholder cards are QA fixtures only and are not published. A complete gallery rebuild requires the release archives available in Cloudflare's checkout; those archives were not duplicated into this isolated source workspace.

Published gallery runtime 7879af6fc3dd445a2d333ed03487bc86a473a25e to main. Cloudflare deployment succeeded; live stylesheet and font returned HTTP 200 and exact SHA-256 matches. Live CUA confirmed all 48 actual theme cards and Inter typography.
