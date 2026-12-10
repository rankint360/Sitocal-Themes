# Consistent Interface Capitalization — 2026-12-10

Applied the owner's text style across the shared SiteLocal UI: title case for headings, buttons, tabs, navigation, card titles, metric labels and table headers; normal sentence case for descriptions and supporting prose. Removed forced all-caps display strings and runtime uppercase formatting in homepage labels, workspace groups and Admin chrome. Preserved acronyms, brands, form values, code/URLs, semantic quotations/highlights and explicitly marked data-preserve-case content. The CSS layer automatically covers newly rendered controls, light/dark views and responsive layouts without rewriting stored customer data. Theme preview iframes and customer website source remain isolated.

The separate rankint360/Sitocal-Themes gallery receives matching chrome rules. Platform source remains in rankint360/SITOCAL; no customer themes were restyled. Preserved the newer three-reference-themes pending records from remote main.

Validation: npm run check passed; full suite 221/221 passed; final UI/brand/sitewide checks 15/15 passed after the last label refinements. Built-in browser review could not complete: the preview tool returned an expired-continuation error. No visual approval is claimed. Release asset verification is recorded after publication. PageSpeed configuration is paused at selecting the Google Cloud Integration project, awaiting the owner.


Gallery scope: pages/sitelocal-gallery.css only. Uses the existing final stylesheet link; all customer preview iframe documents remain untouched.
