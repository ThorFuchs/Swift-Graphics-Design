# Typography catalog review — B01: Sans, Serif, Slab

**Date:** 2026-12-18
**Status:** DESIGN SHORTLIST ACCEPTED (user review, 2026-12-18) — not final selector/resource admission. Optional comparators remain comparators; provisional defaults remain provisional.
**Related:** [Frozen 20-category taxonomy](Typography-Taxonomy-R1.md) · [Approved superfamily intents](Typography-Superfamilies-Discovery-W3.md).

## Method and review sequence

The legacy semantic catalog contains 61 distinct proposed families (36 baseline discussion, 25 W2 discoveries) plus two math-only comparators. It is not the shipped resource inventory. The current [FontSources.lock.json](FontSources.lock.json) has 18 historical expected-resource entries; it is not evidence that font bytes are installed/admitted. Read both the retained chat attachments Swift-Graphics-Design-Semantic-Font-Catalog.json (SHA-256 a95f7fd8813bcdadd0fcbcac9ad0e619fe1f6f9059a1e9a5e7f327602de23bee) and Swift-Graphics-Design-Font-Candidates-W2.json (SHA-256 3a95cf315d649ad3aee89d375638fc926601e0ac38cbdabbd41b58b47a546dfa). Do not erase unselected families from historical evidence.

Review blocks: B01 sans/serif/slab; B02 mono/condensed; B03 handwritten/script/comic; B04 graffiti/blackletter/display; B05 stencil/ornamental/retro; B06 grunge/techno/effects; B07 math/emoji/language. The 20 category identifiers, two-segment selector grammar, four allowed grouping intents and no implicit substitution remain unchanged. No target count is a requirement; roughly 50–70 purposeful families is a planning hypothesis. Count family identities, not individual styles, faces, variable instances or default aliases. Each family has one primary class. Add a candidate only for a distinctly useful design or function. Existing resource locks and runtime defaults are unchanged until explicit migration/qualification.

## 1. Sans: 11 proposed families

| Selector | Family | Disposition / rationale |
|---|---|---|
| sans.source | Source Sans 3 | Baseline; source member; retains provisional sans default |
| sans.plex | IBM Plex Sans | Baseline; technical family |
| sans.libertinus | Libertinus Sans | Accepted grouping candidate; humanist book typography |
| sans.roboto | Roboto | Accepted grouping candidate; compare Roboto Flex for one canonical family |
| sans.interface | Inter | Baseline; UI/small-size text |
| sans.geometric | Montserrat | Baseline; geometric signage character |
| sans.grotesque | Space Grotesk | Baseline; contemporary idiosyncratic grotesque |
| sans.humanist | Fira Sans | W2; humanist technical voice |
| sans.rounded | Quicksand | Baseline; friendly rounded geometry, display origins; measure small-size suitability |
| sans.expanded | Encode Sans Expanded | Baseline; horizontal compact-layout contrast |
| sans.accessible | Atkinson Hyperlegible Next | Baseline; dedicated letter/digit distinction |

**Additional comparator:** [Jost](https://github.com/indestructible-type/Jost), OFL, modernist 1920s geometry; compare with Montserrat, proposed optional sans.modernist only if distinctly useful. No separate grouping.

**Legacy migration triage (all 23 old sans entries accounted for):** Roboto Condensed, IBM Plex Sans Condensed, Bebas Neue, Fira Sans Condensed, Open Sans Condensed and Oswald transfer to B02 (Bebas Neue may ultimately be display if purpose dictates; W2 Open Sans Condensed witness has family name Open Sans, so confirm distinct identity/width, do not misrepresent as proven). Exo 2 to B06 techno; Syncopate to B04 display evaluation. Work Sans, Archivo, Lato, DejaVu Sans, Comfortaa, Raleway are retained comparators, not bundled by default. Comfortaa vs Quicksand; Work Sans / Archivo / Lato vs selected general-purpose designs; Raleway if an elegant type intent warrants it; DejaVu as symbol coverage comparator, not silent fallback. The prior sans.technical proposed alias is Plex's grouping intent, not another physical family. The old key namespace is still historical; no executable migration here.

Sources: [Font Squirrel Space Grotesk](https://www.fontsquirrel.com/fonts/spacegrotesk), [Fira Sans](https://www.fontsquirrel.com/fonts/fira-sans), [Space Grotesk upstream](https://github.com/floriankarsten/space-grotesk), [Atkinson Next](https://www.brailleinstitute.org/about-us/news/braille-institute-launches-enhanced-atkinson-hyperlegible-font-to-make-reading-easier/), [Quicksand design](https://github.com/andrew-paglinawan/QuicksandFamily), [Montserrat](https://github.com/JulietaUla/Montserrat).

## 2. Serif: 10 proposed families

| Selector | Family | Disposition / rationale |
|---|---|---|
| serif.plex | IBM Plex Serif | Baseline; technical/editorial; retains provisional serif default |
| serif.source | Source Serif 4 | Accepted grouping; optical-size family |
| serif.libertinus | Libertinus Serif | Accepted grouping; preferred successor of Linux Libertine, not automatic compatibility alias |
| serif.roboto | Roboto Serif | Accepted grouping; variable optical/width/weight/grade |
| serif.classical | EB Garamond | Baseline; Renaissance old style |
| serif.english-oldstyle | Libre Caslon Text | New; English Caslon idiom, web-text-oriented modern interpretation |
| serif.transitional | Libre Baskerville | Baseline; transitional high-quality text |
| serif.didone | Bodoni Moda | Baseline; high-contrast neoclassical design |
| serif.literary | Alegreya | W2; dynamic, calligraphy-informed literary rhythm |
| serif.humanist | Gentium | W2 Gentium Plus successor; v7 family rename and metrics changes require requalification |

**Legacy triage (all 10 old serif entries accounted for):** Bitter transfers to slab; Playfair Display and Cinzel transfer to B04 display comparison (editorial vs inscriptional respectively; verify primary selection intent). Linux Libertine tested witness is retained as historic evidence, prefer Libertinus Serif going forward. Gentium Plus is not byte- or metric-compatible by assumption with Gentium v7; retain old witness. The other old serif candidates are in the table. [TeX Gyre Pagella + Pagella Math](https://ctan.org/pkg/tex-gyre-math) is a high-value additional Palatino-inspired text/math comparator for later review, not a fifth superfamily. Instrument Serif / Libre Caslon Display remain potential editorial-display comparators.

Sources: [Libre Caslon Text upstream](https://github.com/thundernixon/Libre-Caslon), [Libre Baskerville notice](https://www.fontsquirrel.com/license/libre-baskerville), [Gentium v7 transition](https://software.sil.org/lcgfonts/charis-doulos-gentium-andika-v7-000/), [Alegreya source](https://github.com/huertatipografica/Alegreya), [Libertinus](https://github.com/alerque/libertinus), [Source Serif](https://github.com/adobe-fonts/source-serif), [Roboto Serif](https://github.com/googlefonts/roboto-serif).

## 3. Slab: 6 proposed families

| Selector | Family | Disposition / rationale |
|---|---|---|
| slab.default | Bitter | From legacy serif.slab; sturdy readable slab; R1 provisional default |
| slab.roboto | Roboto Slab | Accepted grouping candidate |
| slab.geometric | Arvo | New; nearly monolinear, angular/geometric slab |
| slab.classical | Besley | New; Clarendon-inspired bracketed antique slab, wide weights/widths (do not simultaneously classify as condensed) |
| slab.elegant | Josefin Slab | New; light, 1930s-inspired geometric/Scandinavian expression |
| slab.expanded | BioRhyme Expanded | New; assertive horizontal slab; compare existing separate Expanded files with modern BioRhyme variable width design and choose one exact artifact/preset |

Bree Serif/Crete Round (rounder and warmer), Zilla Slab and Aleo (other contemporary reading slabs) are comparison reserves, not admissions. Previously recorded Ultra and Alfa Slab One remain deferred to display because poster lettering is their defining selection intent; no duplicate classification. Source: [Font Squirrel Slab Serif list](https://www.fontsquirrel.com/fonts/list/classification/slab%20serif), [Font Squirrel Josefin Slab](https://www.fontsquirrel.com/fonts/josefin-slab), [Arvo designer](https://antonkoovit.com/typefaces/arvo), [Besley source](https://github.com/indestructible-type/Besley), [BioRhyme designer](https://www.aoifemooney.org/biorhyme), [BioRhyme Expanded](https://fontsource.org/fonts/biorhyme-expanded/about).

## 4. Result, limitations and next block

27 distinct family proposals in B01, excluding alternative candidates and aliases. The six additional families beyond baseline/superfamily membership/successor candidates are not all automatically admitted; specifically Arvo, Besley, Josefin Slab, BioRhyme Expanded, Libre Caslon Text are proposed new members; Jost is a comparison-only new candidate. Existing Font Squirrel Sans/Serif category lists were not retrievable in the web research interface on this pass; targeted individual results, legacy audit, the retrievable Slab list and upstream sources support the comparison. No fresh font binaries, rendered metric tests, exact per-artifact license qualification or lockfile updates in this record.

Preserve default evidence (Source Sans 3, IBM Plex Serif, Bitter); bare selector/default equivalence is a future qualified binding, not a new resource. Compare exact versions, font files, glyph coverage including Latin/Greek, optical size, glyph distinguishability, weight/style completeness, actual horizontal advance in equal optical conditions, file size, license and rendering. Existing lock entries for Noto remain historical until a controlled migration. B02 will include the existing transferred candidates, Cascadia and other coding fonts (Monaspace, Iosevka, JetBrains Mono), and consider [Libre Caslon Condensed](https://github.com/ertekinno/libre-caslon-condensed) as a genuinely distinct condensed serif candidate; no fifth grouping admitted. B07 already has STIX Two Math, IBM Plex Math, Libertinus Math as three distinct candidates; retain OpenMoji only for emoji, no new SVG font category.
