# Component map - Digital Stones v2.3 (local evaluation)

v2.3 retains five actual MIT-labeled components with verified full upstream source notices, two original React controls and four independently authored native interfaces. Earlier uncertain-notice sources are removed from this export. See LICENSE-AUDIT-2026-12-26.md, component-licenses and Pages third-party notices. Exact author/source links visible; no marketplace demo assets. Local only; publication authorization and broader service-terms/rights review remain separate.

| ID | Component | Registry/source | Evaluation |
|---|---|---|---|
| 10003 | Sterling Gate Kinetic Navigation | https://21st.dev/r/hardikkashiyani123456788/sterling-gate-kinetic-navigation | Deferred: full-screen competing nav; reviewed code changes global GSAP defaults and needs focus trap; keep existing accessible desktop navigation. |
| 47873 | Meniscus Liquid Bottom Nav | Prior reference; excluded source | Removed from v2.3; original native five-section responsive navigation, links and selected states. |
| 47001 | Paper Fold Section | https://21st.dev/r/ajith66310/paper-fold-section | Deferred: 3D WebGL/GSAP external renderer complexity and motion; no added benefit for frozen evidence. |
| 50401 | Bookshelf | https://21st.dev/@starc007/components/beui-bookshelf | Integrated actual Motion bookshelf; one recorded case and two clearly labeled method/verification guides. |
| 12414 | Stacking Cards | https://21st.dev/r/nikhiljainsam/stacking-cards | Deferred: original adds global smooth scroll and duplicate full-height hero/footer; conflicts with long-form scrolling and accessible reference retrieval. Reviewed source. |
| 54516 | Avara Image Compare | Excluded in v2.1; no verified license | Removed copied source and compiled input, replaced by original native range control. |
| 19825 | Chapter Scrubber | https://21st.dev/@ruixen.ui/components/chapter-scrubber | Integrated actual spring tick rail; complete original chronology and native selector also retained. |
| 13386 | Flexnative Tabs | https://21st.dev/@felipemenezes098/components/flexnative-tabs | Integrated actual tab primitive for compare/gallery; keyboard roving focus, local semantic styling. |
| 48886 | Squish Switch | Prior reference; excluded source | Removed from v2.3; original native bilingual segmented buttons with aria-pressed and keyboard operation. |
| 44747 | Liquid Glass Accordion | Prior reference; excluded source | Removed from v2.3; original native grouped details/summary register, all 14 topics and expand/collapse, no duplicate fallback. |
| 25311 | Stats Bento | https://21st.dev/@uilayout.contact/components/stats-bento | Integrated actual bento grid with only documented pixel/byte counts and dimensions; removed fictitious market stats and growth. |
| 37625 | Glass Folder Cards | Prior reference; excluded source | Removed from v2.3; original native file-set details group exact download links, no duplicate list. |
| 9552 | Copy Code Button | Excluded in v2.1; no verified license | Removed copied source and compiled input, replaced by original local clipboard control. |
| 6778 | Boxy App Icons | https://21st.dev (catalog ID 6778; supplied reference not retrieved) | Deferred: generic app icons are not appropriate for the editorial archive. |
| 27014 | GSAP Card Flip | https://21st.dev (catalog ID 27014; supplied reference not retrieved) | Deferred: flip duplicates actual shelf/compare and may conceal essential evidence. |
| 54295 | Particle Agent | https://21st.dev (catalog ID 54295; supplied reference not retrieved) | Deferred: live particles would suggest an actual agent process, not a preserved record. |
| 31036 | Lanyard Badge | https://21st.dev (catalog ID 31036; supplied reference not retrieved) | Deferred: a lanyard badge may imply independent certification or institutional identity. |
| 50434 | Depot Delivery / Order | https://21st.dev (catalog ID 50434; supplied reference not retrieved) | Deferred: commerce/purchase metaphors are inappropriate for research evidence. |
| 46397 | Media Gallery | https://21st.dev/r/aadixc0de/media-gallery | Deferred: 193 kB retrieved code multi-select media-management risks irrelevant complexity; use Image Gallery. |
| 47219 | Image Gallery | https://21st.dev/@my/components/image-gallery | Integrated actual gallery with local original, exact archived replay and separately labeled editorial cover, with local adapters for source-provided helper imports. |
| 52696 | Scroll Word Reveal | https://21st.dev (catalog ID 52696; supplied reference not retrieved) | Deferred: text reveal may delay essential claim limits; prefer immediately readable text. |

## Build
Install pinned package-lock dependencies offline when cache is available, using `npm ci --offline --ignore-scripts --no-audit --no-fund` inside component-preview, then `npm run build`. For the local review we installed the same package lock into a separate QA folder; `COMPONENT_DEPS=/path/to/QA node build.mjs` produces same static JS/CSS. No remote runtime network. The scoped project rights declaration is in LICENSES.md; service-terms redistribution scope and final public approval remain separate. Original v1.3 remains independently usable.

