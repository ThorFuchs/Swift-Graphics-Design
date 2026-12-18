# Adobe Source — Discovery Wave 3 upstream snapshot

**As of 2026-12-18 (UTC-derived release dates). Status: research evidence and candidate proposal, not resource admission.**  
Related frozen decision: [Typography Taxonomy R1](Typography-Taxonomy-R1.md).

## 1. Inventory

The public GitHub repository search for `source in:name` within [adobe-fonts](https://github.com/adobe-fonts) returned 19 repositories: 10 font projects with downloadable GitHub releases (including one monochrome alpha), six incomplete Indic design projects, and three packaging/test/example repositories. The latest font-release tags (rather than npm package versions or branch tip timestamps) were verified via GitHub release lists. This is a snapshot, not a claim that every repo is production-ready.

| Project | Latest font release located | Published | Proposed relevance |
|---|---|---|---|
| Source Sans 3 | [3.052R](https://github.com/adobe-fonts/source-sans/releases/tag/3.052R) | 2023-04-04 | Core Western sans; `sans.source` |
| Source Serif 4 | [4.005R](https://github.com/adobe-fonts/source-serif/releases/tag/4.005R) | 2023-01-20 | Core Western serif; `serif.source` |
| Source Code Pro | [2.042R-u/1.062R-i/1.026R-vf](https://github.com/adobe-fonts/source-code-pro/releases/tag/2.042R-u/1.062R-i/1.026R-vf) | 2023-04-12 | Core Western mono; `mono.source` |
| Source Han Sans | [2.005R](https://github.com/adobe-fonts/source-han-sans/releases/tag/2.005R) | 2025-06-18 | CJK sans; `language.cjk` candidate |
| Source Han Serif | [2.003R](https://github.com/adobe-fonts/source-han-serif/releases/tag/2.003R) | 2024-07-30 | Optional CJK serif; defer |
| Source Han Mono | [1.002](https://github.com/adobe-fonts/source-han-mono/releases/tag/1.002) | 2019-06-03 | Pan-CJK coding resource; defer |
| Source Han Code JP | [2.012R](https://github.com/adobe-fonts/source-han-code-jp/releases/tag/2.012R) | 2020-11-25 | Japanese/Latin coding resource; defer |
| Source Emoji BnW | [1.017](https://github.com/adobe-fonts/source-emoji/releases/tag/1.017) | 2016-11-04 | Monochrome alpha; exclude from color emoji role |
| Source Hebrew Sans | [1.042](https://github.com/adobe-fonts/source-hebrew-sans/releases/tag/1.042) | 2026-12-09 | Hebrew UI; compare with Plex for `language.hebrew` |
| Source Arabic Sans | [1.032](https://github.com/adobe-fonts/source-arabic-sans/releases/tag/1.032) | 2026-12-09 | Arabic UI; compare with Plex for `language.arabic` |

Source Sans and Source Code Pro each have 14 static OTF faces in their release-branch OTF directories (7 weights × upright/italic). Source Serif 4 has 60 static OTF faces (6 weights × 5 optical sizes × upright/italic); its variable fonts expose optical size and weight. See [Adobe's explanation of optical sizes](https://blog.adobe.com/en/publish/2021/03/04/source-serif-gets-optical-sizes). Count models/static files separately, not as separate semantic families.

**Recent discovery:** Source Arabic Sans 1.032 and Source Hebrew Sans 1.042 both have public release archives dated December 9, 2026, containing OTF, TTF, WOFF and WOFF2. Each upstream source repository includes an explicit SIL Open Font License 1.1 with reserved name Source: [Arabic LICENSE.md](https://github.com/adobe-fonts/source-arabic-sans/blob/main/LICENSE.md), [Hebrew LICENSE.md](https://github.com/adobe-fonts/source-hebrew-sans/blob/main/LICENSE.md). Verify the tagged release's exact license and binary bytes before redistribution.

## 2. CJK scope and storage

Source Han Sans/Serif offer several distribution configurations and regional glyph forms for Japanese, Korean, Simplified Chinese and Traditional Chinese (including Taiwan and Hong Kong variants). Select region-specific or language-tagged faces deterministically; do not download all variants indiscriminately. Source Han Mono is derived from Han Sans and Source Code Pro, with 70 instances (7 weights × 5 language variants × 2 styles); the release contains a roughly 122 MB TTC plus much larger source archives. Source Han Code JP is the Japanese-specialized Latin/Japanese code font with different advance-width conventions between Latin and CJK. Both are optional resources only, not replacements for the qualified Western fixed-cell mono role. See each linked release and upstream README. Source Han and the corresponding Noto CJK branded designs are related; the user's aesthetic exclusion of Noto as a selected superfamily must not inadvertently exclude Adobe's agreed Source Han candidates.

## 3. Other Source projects (not resource candidates)

The public GitHub repository release lists for the following six projects are empty. Their READMEs describe incomplete design/setup resources rather than completed typeface releases. No expansion of the agreed writing-system scope is proposed.

- [source-kannada-sans](https://github.com/adobe-fonts/source-kannada-sans)
- [source-tamil-sans](https://github.com/adobe-fonts/source-tamil-sans)
- [source-devanagari-sans](https://github.com/adobe-fonts/source-devanagari-sans)
- [source-gurmukhi-sans](https://github.com/adobe-fonts/source-gurmukhi-sans)
- [source-bengali-sans](https://github.com/adobe-fonts/source-bengali-sans)
- [source-gujarati-sans](https://github.com/adobe-fonts/source-gujarati-sans)

### Infrastructure, not additional typeface families

- [Source Han Super OTC](https://github.com/adobe-fonts/source-han-super-otc): combines already-listed Source Han/Noto CJK families into large collections. Do not bundle as a new family.
- [Source LOCL Test](https://github.com/adobe-fonts/source-locl-test): 12-font collection expressly designed to test OpenType `locl` GSUB and language tagging for East Asian regional variants. Valuable **test-only fixture** for deterministic CJK projection, never a production fallback font.
- [VF-first Source Serif](https://github.com/adobe-fonts/vffirst-source-serif): variable-font build/feature-file syntax example based on Source Serif 4, not a distinct released family.

Source Emoji BnW 1.017 is a 2016 black-and-white alpha with incomplete/provisional artwork. R1 requires full-color emoji; keep OpenMoji instead. No dedicated Source Math or Source Condensed project was identified in the checked Source inventory; do not invent selectors for absent members.

## 4. Candidate integration with R1

- Western core group: Source Sans 3, Source Serif 4, Source Code Pro. Source Sans 3 already appears in the baseline discussion; Source Code Pro is a W2 candidate; admit Source Serif 4 only after qualification.
- International companion group: Source Han Sans, Source Arabic Sans, Source Hebrew Sans. Compare the newly released Arabic/Hebrew fonts with IBM Plex counterparts before deciding the default. Consider Source Han Serif only if a concrete serif CJK use case warrants the footprint; defer Han Mono and Han Code JP.
- The R1 two-segment selector contract remains unchanged. Use `language.arabic`, `language.hebrew`, `language.cjk` and an independent explicit superfamily preference/context where needed, instead of introducing a third segment or duplicating categories. A requested group lacking a qualified member must report that fact.
- Pin exact upstream releases, hash selected font files, check individual license, style availability, Unicode coverage, actual advances, metrics, shaping/bidi and region-specific glyph selection; test LOCL-only witness through supported renderers. No changes to active font roles, selectors/schema, lockfiles, runtime behavior, or bundled resources in this research snapshot.
