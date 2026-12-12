## Primary photography and Builder workflow verification

The separate library remains **48 themes**; its **12 built-in Builder designs** give 60 choices in each Builder selector. All 12 passed actual editor customization, draft preview, save/reload, saved preview and ZIP checks on disposable local data.

Replaced **67 repeated photographs across 32 themes**, retaining each theme's existing frames and motion. Updated alt text across 798 pages and retained current Pexels provenance in source/assets/photo-refresh.json. The first three primary photograph asset selections have no byte-identical collisions across the 48 current releases; related supporting photos may still repeat.

Rechecked **1049 HTML pages** at 1366, 390 and 320px (**3147 checks**), all 997 editable pages through saved previews and ZIPs, and desktop/mobile exported pages. Preserved the previous package versions so saved customer drafts keep their package mapping. Both selectors passed loading/scrolling for all 60 cards; the completed Drainora build opened in the editor, saved an edit and displayed the saved preview.

The library header's upper-right button links to https://sitelocal.cc/ and reads “Build Dream Website with SiteLocal”; the intro, heading and title pill are centered. The header is already live. Versioned card-image URLs refresh previews after theme updates. Assembly validation now inventories files and caches repeated absolute links without reducing missing-path checks.

Validation: npm run check; 258/258 npm tests; five gallery validator tests; full sequential refreshed-theme audits and saved/export checks. See docs/PHOTO-REFRESH-AUDIT.json and docs/PRIMARY-PHOTO-AUDIT.json. Final image publication and rollout verification are pending.

Refreshed all 60 scrolling mockups after painting every page section, fixing blank offscreen photographs. The gallery uses 48 independent snapshots; each Builder selector uses all 60 with content-hash revisions. Historical exports remain immutable. Corrected excessive portrait heights in both Jetbrook designs and six malformed local-image preload paths; their complete responsive audits pass again. See docs/MOCKUP-PAINT-VERIFICATION.json.

Fixed a stale-preview cache issue: preview index JSON is no-store and the Builder bypasses previously cached indexes. Content-versioned photographs remain cacheable. HTTP regression checks cover GET and HEAD for both metadata and images.

# Dentrelief full nationwide directory complete and live — 2026-12-10

Dentrelief Dental Care 1.1.0 now contains the complete published reference sitemap: 4,406 editable HTML pages, comprising 47 states, 1,099 cities, 3,217 ZIP pages, the national directory and 42 supporting pages. This supersedes the old 174-page sample. The reference does not publish every US city/ZIP; all of its published pages are included. Every one of 196,924 detected content fields is editable.

Verified deployment, editing, all-page previews and ZIP exports are documented in the [full-directory completion record](docs/DENTRELIEF-FULL-DIRECTORY.md).

# Three new reference themes live — 2026-12-10

Alderwick Kitchens, Overcrest Garage Doors and Dentrelief Dental Care are live in the [48-theme library](https://themes.sitelocal.cc/) and both Builder previews. Source/deployment ZIPs, setup guides, two variation prompts per theme and exact scope records are in their folders. See [verified release record](docs/THREE-REFERENCE-THEMES-RELEASE.md).

# SiteLocal platform identity — 2026-12-05

Published from main commit d79034b61d4341d3bf6f1f654db3c531d6a066d9. Cloudflare workflow 47613370188 passed full theme validation and production deployment. Live gallery assets match release SHA-256 digests and all 45 themes remain listed. Visual QA remains pending after Computer Use was stopped.

The shared gallery now uses the approved SiteLocal pin mark and Cobalt District design system. Customer theme packages, demo business identities, hostname and selection links are preserved. The Pages build copies the gallery stylesheet and two SVG assets; the existing workflow deploys changes in `pages/**`.

# Sitocal Themes

Shared theme library for Sitocal. Each theme has its own folder, versioned Netlify deployment and editable source ZIPs, setup guide, variation prompts, and SHA-256 checksums. Source code and artwork are bundled in the editable source ZIPs.

| Theme | Version | Design | Files |
| --- | --- | --- | --- |
| Dentrelief Dental Care | 1.1.0 | Full published nationwide directory: 4,406 editable pages, 1,099 cities and 3,217 ZIP pages | [Dentrelief Dental Care](DentreliefDentalCare/) |
| Overcrest Garage Doors | 1.0.0 | 11-page red/charcoal garage-door reference layout | [Overcrest Garage Doors](OvercrestGarageDoors/) |
| Alderwick Kitchens | 1.0.0 | 62-page Grand Rapids kitchen-remodeling reference layout | [Alderwick Kitchens](AlderwickKitchens/) |
| Saguaro Bath & Remodel | 1.0.0 | Gilbert bathroom-remodeling reference layout, 48 pages | [Saguaro Bath & Remodel](SaguaroBathRemodel/) |
| Citruswatch Pest Care | 1.0.0 | Navy/amber DeLand pest-care reference layout, 32 pages | [Citruswatch Pest Care](CitruswatchPestCare/) |
| Cedarspan Plumbing | 1.0.0 | Complete 53-page Hickory plumbing reference layout | [Cedarspan Plumbing](CedarspanPlumbing/) |
| Dryhaven Water Removal | 1.0.0 | Teal/cream photographic water-removal reference layout, 13 pages | [Dryhaven Water Removal](DryhavenWaterRemoval/) |
| Ventmere Ductless | 1.0.0 | Navy/cyan mini-split reference layout, 28 editable pages | [Ventmere Ductless](VentmereDuctless/) |
| Loftmark Insulation | 1.0.0 | Teal/cream insulation reference adaptation, 36 pages | [Loftmark Insulation](LoftmarkInsulation/) |
| Loftmark Studio | 1.0.0 | Forest/stone split-photo editorial variation, 36 pages | [Loftmark Studio](LoftmarkStudio/) |
| ClearFlow | 1.5.0 | Forest/ivory drain-service design | [ClearFlow](ClearFlow/) |
| Drainora | 1.3.0 | Faithful dark-purple clone of the original template | [Drainora](Drainora/) |
| Copperline | 1.3.0 | Navy/copper, technician photography, inspection-first layout | [Copperline](Copperline/) |
| Pestward | 1.3.0 | Faithful NYC rodent-control clone | [Pestward](Pestward/) |
| Pestward Fieldworks | 1.3.0 | Forest palette with a building sketch and entry-point guide | [Pestward Fieldworks](Pestward-Fieldworks/) |
| Trackstead | 1.3.0 | Pueblo garage-door reference clone | [Trackstead](Trackstead/) |
| Trackstead Forge | 1.3.0 | Charcoal and copper garage-door troubleshooting | [Trackstead Forge](Trackstead-Forge/) |
| Canopy Harbor | 1.3.0 | Miami general pest-control reference clone | [Canopy Harbor](Canopy-Harbor/) |
| Canopy Harbor Habitat | 1.3.0 | Teal and citrus pest inspection guide | [Canopy Harbor Habitat](Canopy-Harbor-Habitat/) |
| Tidewell Plumbing | 1.3.0 | Naples plumbing reference clone | [Tidewell Plumbing](Tidewell-Plumbing/) |
| Tidewell Service Desk | 1.3.0 | Plum and sand plumbing service guide | [Tidewell Service Desk](Tidewell-Service-Desk/) |
| SlabTrace | 1.3.0 | Baltimore slab-leak reference clone | [SlabTrace](SlabTrace/) |
| SlabTrace Survey | 1.3.0 | Slate and amber leak inspection guide | [SlabTrace Survey](SlabTrace-Survey/) |
| Jetbrook | 1.3.0 | Jupiter drain-cleaning reference clone | [Jetbrook](Jetbrook/) |
| Jetbrook Linecheck | 1.3.0 | Drain diagnostics with a pipe-route sketch | [Jetbrook Linecheck](Jetbrook-Linecheck/) |
| DuneShield | 1.3.0 | Naples household pest-control reference clone | [DuneShield](DuneShield/) |
| DuneShield Courtyard | 1.3.0 | Olive and sand household inspection guide | [DuneShield Courtyard](DuneShield-Courtyard/) |
| CivicBastion | 1.3.0 | Los Angeles pest-management reference clone | [CivicBastion](CivicBastion/) |
| CivicBastion Routebook | 1.3.0 | Indigo visit-planning and access guide | [CivicBastion Routebook](CivicBastion-Routebook/) |
| Palmetto Ledger | 1.3.0 | Naples property pest-control reference clone | [Palmetto Ledger](Palmetto-Ledger/) |
| Palmetto Ledger Steward | 1.3.0 | Plum property prevention and recurring checks | [Palmetto Ledger Steward](Palmetto-Ledger-Steward/) |
| Carrygrove Moving | 1.3.0 | Austin moving reference clone | [Carrygrove Moving](Carrygrove-Moving/) |
| Carrygrove Roomplan | 1.3.0 | Warm neutrals with room inventory and loading guide | [Carrygrove Roomplan](Carrygrove-Roomplan/) |
| Rillstead Restoration | 1.3.0 | Springfield water damage reference clone | [Rillstead Restoration](Rillstead-Restoration/) |
| Rillstead Drybook | 1.3.0 | Teal drying record and room assessment guide | [Rillstead Drybook](Rillstead-Drybook/) |
| Redbank Recovery | 1.3.0 | Austin water damage reference clone | [Redbank Recovery](Redbank-Recovery/) |
| Redbank Incident Desk | 1.3.0 | Burgundy incident timeline and crew handoff | [Redbank Incident Desk](Redbank-Incident-Desk/) |
| Cascade Junction Plumbing | 1.3.0 | Seattle plumbing reference clone | [Cascade Junction Plumbing](Cascade-Junction-Plumbing/) |
| Cascade Junction Fixture Desk | 1.3.0 | Slate and brass with a fixture symptom guide | [Cascade Junction Fixture Desk](Cascade-Junction-Fixture-Desk/) |

The latest release updates photo framing and motion across all 29 themes. See [audit notes](PHOTO-AUDIT.md).

## Deploy a theme

Download its `*-netlify-deploy-*.zip`, extract it, and upload the extracted directory containing `index.html` to Netlify. The ZIP is already built. For repository-based development, extract the source ZIP and follow that theme's README.

All forms are demos. No forms, bookings, or payments are connected. Hosted preview URLs and screenshots are pending; this repository does not claim completed visual QA or native Sitocal compatibility. See individual guides for verification and importer limitations.

## Future themes and releases

Keep one top-level folder per theme. Preserve older versioned ZIPs when adding a new release; update the theme guide, checksum file and this catalog. Store future preview screenshots in `<Theme>/previews/` and link verified live preview URLs from its README. Do not commit credentials, customer data, build caches or dependencies. These are versioned artifact files, not GitHub Release objects.
