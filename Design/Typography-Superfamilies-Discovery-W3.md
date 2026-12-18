# Typography superfamilies — Discovery Wave 3 closure snapshot

**Date:** 2026-12-18
**State:** Four grouping intents accepted; font choices are candidates pending resource qualification. No shipped resources or selectors changed.
**References:** [Frozen 20-category taxonomy](Typography-Taxonomy-R1.md) · [Adobe Source upstream inventory](Adobe-Source-Discovery-W3.md)

## 1. User decision

Retain IBM Plex and Adobe Source, and accept Libertinus and Google Roboto as two additional curated superfamily grouping intents. The user explicitly accepted these four in the design discussion. Noto remains intentionally excluded from selection. Keep the 20 primary categories, two-segment selector contract, existing provisional defaults, independent style/capability metadata and explicit membership policy unchanged.

| Group | Proposed semantic mappings | Character |
|---|---|---|
| plex | sans, serif, mono, condensed, math | modern technical/editorial |
| source | sans, serif, mono; script companions separately | versatile/international |
| libertinus | sans, serif, mono, math, display, ornamental | classical editorial/scientific |
| roboto | sans, serif, slab, mono, condensed | modern digital/readability |

The R1 JSON records candidate members individually. Source Han Sans, Source Arabic Sans and Source Hebrew Sans are candidates for the contextual language selectors, not additional subcategories or guaranteed fallbacks. Compare Roboto with Roboto Flex before pinning one canonical sans member. Libertinus Serif Initials is limited decorative initial lettering; do not assume arbitrary Unicode coverage or declare it the ornamental default without proof. Do not select or distribute Libertinus Keyboard by implication.

## 2. Evidence for the accepted additions

- [Libertinus upstream](https://github.com/alerque/libertinus), [release v7.051](https://github.com/alerque/libertinus/releases/tag/v7.051), [OFL](https://github.com/alerque/libertinus/blob/master/OFL.txt). Sans, Serif, Mono, Math, Serif Display, Serif Initials; Mono only one face. Keyboard is outside the proposed set.
- [Roboto Serif](https://github.com/googlefonts/roboto-serif), [Roboto Flex](https://github.com/googlefonts/roboto-flex), [Roboto Slab](https://github.com/googlefonts/robotoslab), [Roboto Mono](https://github.com/googlefonts/RobotoMono), [Roboto Condensed](https://fonts.google.com/specimen/Roboto+Condensed). Distinct upstream projects and potentially different licenses by artifact; do not infer one license for the whole group. No separate Roboto Math or dedicated Arabic/Hebrew/CJK companion identified in the checked inventory.

## 3. Final survey: additional families and collections, not selected

| Candidate | Finding | Recommendation (not an admission) |
|---|---|---|
| [Microsoft Aptos](https://learn.microsoft.com/en-us/typography/font-list/aptos) | Sans, Serif, Mono, Narrow, Display; [free local download](https://www.microsoft.com/en-us/download/details.aspx?id=106087) is not evidence of permission for package redistribution | No bundling; potential user-installed opt-in only, subject to rights |
| [Apple San Francisco and New York](https://developer.apple.com/documentation/technotes/tn3214-validating-the-fonts-you-ship-in-your-app?changes=latest_major) | System fonts; Apple prohibits bundling copies of its own font families | Native system API only, not portable resources |
| [Cascadia](https://github.com/microsoft/cascadia-code) | OFL coding/mono with and without ligatures | Existing mono candidate; no fifth superfamily |
| [Monaspace](https://github.com/githubnext/monaspace) | OFL 1.1; five metric-compatible variable code faces, Neon, Argon, Xenon, Krypton and Radon; release v1.400 | Targeted programming specimen candidate; all remain mono by primary-class rule |
| [TeX Gyre](https://ctan.org/pkg/tex-gyre), [Math](https://ctan.org/pkg/tex-gyre-math) | Eight historically distinct text families including Heros, Cursor, Pagella, Termes, Adventor, Bonum, Schola and Chorus; matched math for Pagella, Termes, Bonum and Schola | Valuable source of individually selected classic families/text-math pairs; not one visual superfamily; GUST license per artifact |
| [Latin Modern](https://ctan.org/pkg/lm), [Math](https://ctan.org/pkg/lm-math), [New Computer Modern](https://ctan.org/pkg/newcomputermodern) | Coherent scientific serif/sans/mono/math; alternative branches of Knuth's Computer Modern heritage; NewCM offers broad math and script extensions | Scientific-specialist research only; verify exact license and rendering per file |
| [Fira and FiraGO](https://carrois.com/en/fira/) with [Fira Math](https://github.com/firamath/firamath) and [Fira Code](https://github.com/tonsky/FiraCode) | Sans, condensed/compressed, mono, independent math/code derivatives; no serif | Specialist candidates rather than broad grouping |
| [DejaVu](https://github.com/dejavu-fonts/dejavu-fonts) | Sans, Serif, Mono, Condensed and Math | Broad but less distinctive compared with accepted portfolio |
| [ParaType PT](https://ctan.org/pkg/paratype) | Sans, Serif, Mono, Narrow, Caption | Defer |
| [Liberation](https://github.com/liberationfonts/liberation-fonts) | Metric compatibility with Arial, Times New Roman and Courier New; not a new unified design language | Potential import compatibility, no group |
| [Droid](https://ctan.org/pkg/droid) | Sans, Serif and Mono under Apache 2 for the original Droid fonts | Historically coherent; modern Roboto portfolio preferred |
| [SUSE](https://brand.suse.com/design-language) and [Red Hat](https://legacy.mckltype.com/red-hat/) | Sans/mono; Red Hat Text and Display | Good individual candidates if needed, not wider category coverage |
| [Recursive](https://github.com/arrowtype/recursive) | Variable Sans and Mono, technical expressivity | Specialist candidate |
| [Reforma](https://pampatype.com/reforma) | Serif, hybrid, sans; Creative Commons license requires precise artifact check | Distinctive pairing, not broad grouping |
| [SIL font collection](https://software.sil.org/fonts/) | Charis, Gentium, Andika, Doulos are independently designed; broad script coverage | Potential individual specialists, not one visual family |

The search found no compelling fifth general-purpose group offering enough additional coverage and distinctive character over the accepted four. The comparisons above are a research recommendation, not an exhaustive guarantee or user acceptance of additional candidate families.

## 4. Implementation gate

The accepted names are semantic grouping intents only: each selector requires a single qualified, pinned family identity with actual release bytes, hash, per-artifact license and style/feature/coverage witness. Verify actual fixed-cell advances and code ligatures, MATH table/stretch/assembly behavior, ornamental initial coverage, condensed geometry and optical-size behavior, and script-aware shaping/Bidi/LOCL. Existing resource catalog, default candidates, schema/API, runtime logic and locks are unchanged. No fonts downloaded/bundled; no fifth grouping admitted.
