# Typography taxonomy R1 — decision record

**Date:** 2026-12-18  
**State:** frozen semantic taxonomy (21 primary categories after B06 user decision), not a runtime/resource admission.  
**Machine-readable companion:** [Typography-Taxonomy-R1.json](Typography-Taxonomy-R1.json)

The vocabulary serves Raw Graphics and the Swift Graphics engines. It describes selection intent, not an exhaustive scientific hierarchy of world typography. Initial R1 user review accepted 20 top-level categories; the explicit B06 user decision adds Tuscan as the 21st category. No other primary-class identifiers changed. Existing runtime resources and source locks remain untouched; this is the design input to Discovery Wave 3 and subsequent controlled implementation.

## 1. Frozen category inventory

| Class | Primary selection intent | Provisional default candidate | Illustrative second-level selectors |
|---|---|---|---|
| `sans` | Proportional sans serif | Source Sans 3 | `geometric`, `humanist`, `grotesque`, `expanded`, `plex`, `source`, `libertinus`, `roboto` |
| `serif` | Proportional serif | IBM Plex Serif | `classical`, `transitional`, `didone`, `plex`, `source`, `libertinus`, `roboto` |
| `slab` | Slab-serif typography | Bitter | `roboto` |
| `mono` | True fixed-advance faces for supported spacing glyphs | Cascadia Mono | `programming`, `typewriter`, `plex`, `source`, `libertinus`, `roboto` |
| `condensed` | Purpose-designed compact typography | Roboto Condensed | `plex`, `strong`, `serif`, `roboto` |
| `handwritten` | Personal handwriting and specifically selected historical manuscript hand models | Caveat | `uncial` |
| `script` | Calligraphic and deliberately flowing lettering | Great Vibes | — |
| `comic` | Illustrative narrative lettering | Komika Text | — |
| `graffiti` | Urban and street-art lettering | Open | — |
| `blackletter` | Broken-letter traditions | UnifrakturMaguntia | `fraktur`, `textura`, `rotunda`, `manuscript` |
| `display` | Purpose-designed poster/headline lettering | Archivo Black | `libertinus`, `byzantine` |
| `stencil` | Letterforms intentionally shaped in the manner of physical stencils; physical manufacturability separately qualified | Black Ops One | `military`, `signage`, `industrial`, `serif`, `condensed` |
| `ornamental` | Ornamented alphabetic letters/initials and drop caps | Libertinus Serif Initials | `libertinus`, `renaissance`, `byzantine`, `inscriptional`, `floral` |
| `retro` | Intentional mid-century popular commercial and futurist nostalgia (primarily US, 1940s–1960s) | Fontdiner Swanky | `googie`, `atomic`, `diner`, `signage`, `pulp`, `space-age`, `automotive` |
| `grunge` | Deliberately distressed, worn or rough typography | Rubik Distressed | `distressed`, `typewriter`, `stamp`, `dry-brush` |
| `techno` | Technology-inspired, futuristic and digital typography | Oxanium | `futuristic`, `sci-fi`, `tubular`, `pixel`, `micro-pixel`, `terminal`, `digital`, `glitch` |
| `effects` | Intrinsic visual effects or unusual constructions within letterforms | Monoton | `multiline`, `inline`, `outline`, `extruded`, `wireframe`, `dotted`, `stitched`, `motion`, `sketch` |
| `tuscan` | Decorative display letterform tradition with distinctive branched/mannered terminals, active contours and optional medial/interior decoration | Rye | `inline`, `split`, `shaded`, `spiked` |
| `math` | Font with qualified mathematical typesetting support | STIX Two Math | `plex`, `libertinus` |
| `emoji` | Full-color emoji | OpenMoji Color | — |
| `language` | Supplementary authentic writing-system support | Contextual | `arabic`, `hebrew`, `cjk` |

The set and category names are frozen; examples, defaults, and final family membership are not admissions. For a released category the bare class and `class.default` are equivalent. Unqualified categories with no approved default must not resolve. `language` is the deliberate context-dependent exception: infer supported writing system from the text and require explicit language/region where glyph form is ambiguous; no arbitrary default script. Each family has one primary class, independent of its measured characteristics.

## 2. Selector contract

- Stable flat family IDs identify physical families; semantic selectors are versioned separately.
- At most two dot-separated segments: `class` or `class.selector`. No balanced tree or mandatory subcategories.
- Each published non-language category has one explicitly pinned default. Unknown, unsupported or ambiguous selectors fail with diagnostics, never silently resolve to a different font. Aliases/migrations are explicit and versioned.
- Weight, width, slant, optical size, OpenType features (including programming ligatures), font coverage, language tag and text direction are separate capabilities/options. No synthetic horizontal compression as a substitute for a purpose-designed condensed face.
- One primary class per family; mood, provenance, period, glyph treatment, tool/technique, shape, use, historical origin and superfamily are orthogonal metadata. Existing role names are not redefined by this record.
- Superfamily names are exceptional **allowlisted** selectors, not arbitrary vendor/font names. `plex`, `source`, `libertinus` and `roboto` are approved grouping intents; each actual mapping requires qualified font resources and exact family membership. Missing members do not fall back silently to another group.

## 3. Classification boundaries and migration intentions

| Former concept / candidate | R1 destination |
|---|---|
| Calligraphic | `script` |
| Handdrawn / hand | `handwritten` |
| Programming | `mono.programming` |
| True fixed-width typewriter (Courier Prime) | `mono.typewriter` |
| Special Elite | `grunge.typewriter` — proportional advances verified in B02; user decision prioritizes the worn ink/ribbon effect over nostalgic provenance. No mono or retro membership. |
| Pixel / Press Start 2P | `techno.pixel` |
| LED / numeric displays | `techno.digital`; ordinary numeric labels use tabular figures if qualified |
| Wood type / Western evocation | No automatic Western class or selector. Wood type = technique/provenance; Western = mood/style tag. Tuscan anatomy, where present, belongs to `tuscan` (e.g. Rye `tuscan.inline`); otherwise display/slab, effects, grunge or stencil according to actual defining construction. |
| Grungy rubber stamp | `grunge.stamp` (Frijole design candidate). `stamp` is explicitly not a primary category; ordinary stamp lettering retains its normal class. Postmark and Seal are future composition roles. See [stamp follow-up review](Typography-Catalog-Review-B06-Stamp.md). |
| Unusual intrinsic letter effects | `effects`, e.g. `effects.stitched`, `effects.extruded`, `effects.dotted`, `effects.wireframe` |
| Decorative initials | `ornamental` only for letterforms, not non-letter dingbats |
| Historical designs/revivals | Existing typographic class + provenance; not automatically retro |
| Narrow/condensed families | `condensed` if compactness is their defining selection intent; a width axis alone is not sufficient |
| Experimental data-encoding typeface (Datalegreya) | Comparison-only pending explicit use-case decision; not forced into effects |
| Dingbat/novelty/special | No top-level category; no implicit replacement of retired keys |

Graffiti is distinct from everyday handwriting or comic lettering. Retro is intentionally narrower than general nostalgia: primarily American mid-20th-century (1940s–1960s) commercial lettering, Googie, Atomic/Space Age, diners, automotive signs and pulp posters. Bauhaus, Art Deco, Victorian, Western/wood type and other historical inspirations are not automatically retro. Classify other historical designs by their defining selection intent. Limelight remains a reserve for possible display review, not the retro default. Techno combines pixel, futuristic, sci-fi and digital-display aesthetics. Effects denotes a designed effect in the letterform, not engine-generated shadows/strokes or a miscellaneous novelty bucket. Tuscan is a dedicated anatomical tradition, not synonymous with Western, wood type or generic inlining; an inline sans can remain effects.inline. Stamp-like distress belongs to grunge.stamp; stamp/postmark/seal layouts and ink/embossing treatments are independent of primary font classification. A dedicated display family remains display if expressive display lettering is its primary intent.

Font Squirrel was used for external triangulation ([classification and tags](https://www.fontsquirrel.com/fonts/list/tag)); the R1 vocabulary is a project-specific decision, not a reproduction of their taxonomy.

## 4. Superfamilies and scripts

IBM Plex: proposed `sans.plex`, `serif.plex`, `mono.plex`, `condensed.plex`, `math.plex` (IBM Plex Sans, Serif, Mono, Sans Condensed and Math). Adobe Source: allowlisted grouping in principle; qualify Source Sans 3, Source Serif 4, Source Code Pro and the three supplementary-script candidates from [Adobe Source Discovery W3](Adobe-Source-Discovery-W3.md). Libertinus: candidate selectors `sans.libertinus`, `serif.libertinus`, `mono.libertinus`, `math.libertinus`, `display.libertinus`, `ornamental.libertinus`. Roboto: candidate selectors `sans.roboto`, `serif.roboto`, `slab.roboto`, `mono.roboto`, `condensed.roboto` (compare Roboto and Roboto Flex for the sans slot; not two bindings). See [Superfamilies Discovery W3](Typography-Superfamilies-Discovery-W3.md) for user-accepted grouping intent and qualification boundaries. No Noto as a selected superfamily: deliberate project aesthetic preference, not a claim about technical quality. Existing Noto lock entries remain historical until an explicit, qualified migration.

The Western/LTR design vocabulary is supplemented by `language.arabic`, `language.hebrew`, `language.cjk`. Initial candidates: IBM Plex Sans Arabic/Hebrew and Adobe Source Han Sans. CJK is a script/region umbrella, not one language; resolve language-appropriate glyph variants (e.g. ja, ko, zh-Hans, zh-Hant, including regional distinctions as required). Arabic shaping, bidi behavior, metrics and glyph coverage must be tested separately. The source group may provide coherent alternatives after investigation. No expansion into an arbitrary script × class matrix; no further scripts committed.

Design clarification B03/B04 (user decision, 2026-12-18): `handwritten.uncial` selects Uncial Antiqua as an explicitly chosen historical manuscript hand, rather than a contemporary display or school-hand slot. This does not reclassify all historical book typography. `blackletter` remains the canonical technical category (German display label: Gebrochene Schriften); `blackletter.manuscript` selects Missaali and `display.byzantine` proposes the Greek GFS Nicefore. See the [B04 supplement](Typography-Catalog-Review-B04-Supplement.md). All bindings remain design-only; no new primary class.

Design clarification B05 (user decision, 2026-12-18): accepted 17 design candidates across stencil, ornamental and retro, taking the cumulative shortlist to 107 across 14 classes. Western is not an exception to the narrow retro scope. Rye was deferred to B06 for comparison as `effects.inline`; that comparison was superseded by the B06 Tuscan decision. Western/wood-type tags continue to preserve style discovery independently of class. See [B05](Typography-Catalog-Review-B05.md).

Design clarification B06 (user decision, 2026-12-18): accepted 25 additional design candidates (4 grunge, 8 techno, 9 effects, 4 tuscan), taking the shortlist to 132 across 18 of 21 classes. Tuscan is the sole new primary class; Rye is accepted design-side for tuscan.inline, replacing the B05 comparison only. Grunge goes from Intro Rust (exact app-redistribution license pending) to Rubik Distressed as proposed default; Oxanium, Monoton and Rye are default candidates for techno, effects and tuscan. See [B06](Typography-Catalog-Review-B06.md). The user subsequently confirmed no top-level Stamp; retain accepted grunge.stamp and treat Postmark and Seal as graphic composition roles ([Stamp follow-up](Typography-Catalog-Review-B06-Stamp.md)). The [enclosed lettering / seal spike](Typography-Catalog-Review-B06-Seal-Spike.md) proposes two distinct Effects candidates for separate review; neither is admitted or counted yet. No resource/runtime admission.

Design review B07 (2026-12-18): [Math, Emoji and Language](Typography-Catalog-Review-B07.md) records the reaffirmed STIX Two Math default and existing baselines, measured MATH-table evidence, and proposed `math.sans` (Lete Sans Math) and `emoji.fluent` (Fluent Emoji Color; implementation HOLD). `math.tex` (New Computer Modern Math) remains an optional reserve. No new class, no accepted-count change and no resource/runtime admission. No JoyPixels or Noto addition.

## 5. Discovery Wave 3 and qualification

Preserve the previous 36 baseline-discussion and 25 W2 candidate family identities; do not assume resource admission. Compare targeted additions for comic, graffiti, ornamental, retro, grunge, techno, effects, programming, condensed, and language coverage. Investigate JetBrains Mono, Instrument Serif, Limelight, and other candidates; record upstream repo/tag/commit/bytes/license/hash, face availability and measured Unicode coverage. Measure condensed width at comparable optical size, small-size readability, ambiguous digits/letters and tabular figures. For mono verify actual fixed advances for spacing glyphs rather than aesthetic appearance. For math verify OpenType MATH and layout behavior; for color emoji verify color format and renderer support. For language verify script-specific shaping/bidi and region-specific CJK selection.

Only after qualification publish exact default/selector-to-family mappings, migration diagnostics, catalog/source-lock changes, schema/API updates and cross-engine tests. This design document does not modify the existing shipped/qualified resource binding behavior, create a release, or bundle any font binaries.


B07 emoji confirmation (2026-12-18): OpenMoji Color is the independently confirmed original default (Dec 16 user decision and Dec 17 semantic catalogue). [Emoji confirmation](Typography-Catalog-Review-B07-Emoji-Confirmation.md) proposes `emoji.noto-3d` as a narrowly scoped exception to the exclusion of Noto text and 2D Noto Emoji; official 3D fonts are OFL 1.1, with exact binary and native/export qualification still pending. No new class or runtime binding.
