# Typography catalog review — B06: Grunge, Techno, Effects + Tuscan investigation

**Date:** 2026-12-18
**Status:** DESIGN SHORTLIST ACCEPTED (user review, 2026-12-18) — 25 additional design candidates and Tuscan as the 21st primary category. All defaults and conditional candidates remain subject to qualification; no runtime/resource admission.
**Related:** [R1 taxonomy](Typography-Taxonomy-R1.md) · [B02](Typography-Catalog-Review-B02.md) · [B04](Typography-Catalog-Review-B04.md) · [B05](Typography-Catalog-Review-B05.md).

## 1. Scope and decision boundaries

B01–B05 total 107 design-accepted families across 14 of 20 classes. B06 accepts 21 additional distinct identities in the three existing classes (4 grunge + 8 techno + 9 effects) plus four distinct Tuscan families, giving 132 across 18 of 21 classes. Tuscan is explicitly accepted as the 21st category. B07 math, emoji and language remain to be reviewed. Count identities including conditional candidates, not binaries, files, styles, or released resources. Exceeding ~100 is a planning signal to consolidate against comparable specimens, not a reason to admit near duplicates or sacrifice useful distinct intents. No exact count quota.

- Grunge: visually intentional wear, incomplete transfer, weathering, rough brush/ink surface; not any historic typeface. Special Elite stays proportional grunge.typewriter (B02). Rubber-stamp appearance is an intent, not certified manufacture.
- Techno: futuristic/technological, pixel-grid, electronic readouts, CRT terminals, or digital signal disruption. Retro remains B05's narrow mid-century nostalgia, so modern digital pixel nostalgia still belongs to techno. Programming/true fixed advances are separate mono criteria.
- Effects: letterforms with intentionally constructed visual treatments, e.g. parallel stripes, outlined silhouettes, inlines, relief, perspective wireframe, dots, embroidery, speed lines or pencil hatching. A practical collection of disparate intrinsic letter effects, **not** a generic novelty bucket or engine-generated visual effect. Keep distinct named form traditions in their own class where warranted. Actual 3D geometry, stitching machine output, application of external strokes/shadows, and dynamic data encoding are separate concerns.
- Tuscan: distinct historical decorative display letterform tradition with energetic outlines, unusual branched/mannered terminals and optional medial/interior decoration, shadowing and inlining. Neither synonymous with Inline nor defined by Western American association. Wood type is a technique/provenance tag; Tuscan is the anatomical tradition. Top-level accepted after four notably different license-bearing candidates met the user’s minimum-three criterion. See [Hamilton Wood Type Museum](https://woodtype.org/blogs/news/91-antique-tuscans-in-america) and [Rob Roy Kelly collection](https://rrk.finearts.utexas.edu/woodtype/antique/?_sft_styles-antique=tuscan). Preserve B05 narrow retro, do not resurrect retro.western. Western/wood-type tags remain independently searchable.

All new aliases and defaults are provisional. Exactly one primary class per family; no forced balanced tree. Both R1 taxonomy companions are revised together to 21 by user decision; Rye is accepted design-side for tuscan.inline and the earlier effects.inline comparison is superseded. No runtime selector mutation.

## 2. Grunge — 4 proposed families

| Selector | Family | License / defining intent |
|---|---|---|
| grunge.distressed | [Rubik Distressed](https://github.com/google/fonts/tree/main/ofl/rubikdistressed) | OFL-1.1; Default candidate. Deliberately fractured/worn solid sans ink, broad distressed-graphic voice. Distinct from fine granular Rubik Dirt only by degree; keep one default, not two near-duplicates. |
| grunge.typewriter | [Special Elite](https://github.com/google/fonts/tree/main/apache/specialelite) | Apache-2.0; Previously approved B02 transfer; slightly uneven typewriter ink/ribbon, proportional advances, not mono. Apache-2.0. |
| grunge.stamp | [Frijole](https://github.com/google/fonts/tree/main/ofl/frijole) | OFL-1.1; Heavy slab, irregular double/imperfect printed edges suggest worn rubber-stamp/block print; visual analogy, not documented literal rubber-stamp origin. Distinct from sans distress. |
| grunge.dry-brush | [Road Rage](https://github.com/google/fonts/tree/main/ofl/roadrage) | OFL-1.1; Tall, energetic rough brush lettering with eroded edges; upstream explicitly calls it grunge. Not a second spray/graffiti slot. |

**Comparisons / holds:** [Font Squirrel grunge tag](https://www.fontsquirrel.com/fonts/list/tag/grunge) surfaced Capture It, Dirty Ego, CabinSketch, Chinese Rocks, etc. [Intro Rust foundry](https://www.fontfabric.com/fonts/intro-rust/) has a free download offer, but [general foundry licensing](https://www.fontfabric.com/fontfabric-licensing/) treats app embedding separately; the exact free package license was not obtained. HOLD the former R1 default Intro Rust; no inference that free desktop use authorizes redistribution. Dirty Ego/freeware and Capture It need exact author license evidence; not admitted. [Road Rage upstream](https://github.com/googlefonts/road-rage) explicitly describes the grunge intent. [Rubik Filtered upstream](https://github.com/NaN-xyz/Rubik-Filtered) has numerous script-generated variations. Direct specimens show Rubik Distressed and Rubik Dirt have highly similar bold distressed skeletons; reserve Dirt (1.49 MB), choose Distressed (0.89 MB). Rubik Burned is largely irregular hollow edges, reserve as a possible distinct burned/melt-like effect rather than admit just because of its name. Rubik Broken Fax looked like displaced/mechanical line structures, not ordinary ink distress; reserve against techno.glitch. Frijole is a useful stamp-like slab, not advertised as originally made from rubber stamps. Chinese Rocks remains comparison-only pending exact app-redistribution rights (Adobe Fonts availability insufficient).

## 3. Techno — 8 proposed families

| Selector | Family | License / defining intent |
|---|---|---|
| techno.futuristic | [Oxanium](https://github.com/google/fonts/tree/main/ofl/oxanium) | OFL-1.1; Default candidate. Angular HUD/game-interface geometry, suitable as a broad contemporary technology voice; variable wght 200–800; tested German witness complete. |
| techno.sci-fi | [Orbitron](https://github.com/google/fonts/tree/main/ofl/orbitron) | OFL-1.1; Canonical speculative-future display signage; squared, spacious forms; variable wght 400–900. Scoped use: missing ASCII caret and German opening double quote/ẞ. |
| techno.tubular | [Audiowide](https://github.com/google/fonts/tree/main/ofl/audiowide) | OFL-1.1; Rounded tubular construction for sleek modern electronic/future signage; contrasts with angular candidates. |
| techno.pixel | [Press Start 2P](https://github.com/google/fonts/tree/main/ofl/pressstart2p) | OFL-1.1; Prior W2 choice, classic 8-bit arcade pixel grid; use at appropriate pixel-grid scale rather than arbitrary anti-aliased resizing. |
| techno.micro-pixel | [Tiny5](https://github.com/google/fonts/tree/main/ofl/tiny5) | OFL-1.1; Compact 5-pixel variable pixel matrix; powerful for miniature data display and intentionally low-res graphics. Current binary supports wght, wdth, ROND, BLED, JITT. Compare tuned instances at integral grid multiples. |
| techno.terminal | [VT323](https://github.com/google/fonts/tree/main/ofl/vt323) | OFL-1.1; Narrow CRT text-terminal aesthetic derived from DEC VT320 glyph shapes; intentionally classed by terminal/pixel aesthetic, no claim of general coding/monospace suitability. |
| techno.digital | [DSEG7 Classic](https://github.com/keshikan/DSEG/releases/tag/v0.46) | OFL-1.1; OFL-1.1 upstream tagged v0.46; authentic seven-segment LCD/LED-like numeral display, clock/instrument/readout only. Release ZIP exact binary not yet inspected. Fourteen-segment DSEG14 Classic is a separate comparison candidate, not an automatic fallback or second count. |
| techno.glitch | [Rubik Glitch](https://github.com/google/fonts/tree/main/ofl/rubikglitch) | OFL-1.1; Digital horizontal displacement / signal-error visual idiom. Primary technology aesthetic rather than physical ink wear. Rubik Broken Fax is a comparison reserve. |

**Comparisons / engineering:** [Font Squirrel techno tag](https://www.fontsquirrel.com/fonts/list/tag/techno) includes Exo, Good Times, Kimberley, Ethnocentric. Exo 2 is an excellent broad text-capable technology-inflected sans, but overlaps our existing high-quality sans and Oxanium; reserve, don't count a second default. Proprietary/free-desktop exact distribution not presumed for other examples. Silkscreen is a compact web-graphics pixel reserve compared with Tiny5 and Press Start 2P; Rubik Pixels is a reserve, not another automatic pixel slot. Tiny5 [upstream](https://github.com/Gissio/font_tiny5) explicitly identifies compact 5-pixel variable model; inspect actual variation coordinates and preserve integral-pixel rendering at chosen sizes; no automatic use of jitter or bleed. Press Start 2P's present Google Fonts binary maps all 69 common Greek witnesses; Tiny5 too, but verify true script shaping/legibility. DSEG [author website](https://www.keshikan.net/fonts-e.html), [v0.46 release](https://github.com/keshikan/DSEG/releases/tag/v0.46), and [license at tag](https://github.com/keshikan/DSEG/blob/v0.46/DSEG-LICENSE.txt) confirm OFL. DSEG7 and DSEG14 distinct segment models. Period zero advance, exclamation all-off and tilde all-on per upstream documentation; these are **special display controls**, not ordinary text punctuation. Scope DSEG7 to qualified numeric readout alphabet, preserve literal text/semantics and accessibility; do not normalize other strings into display controls or substitute silently. Classic/Modern/Mini variants not automatically bundled. DSEG7 Classic is conditional until exact license-bearing release binary and semantic character mapping are verified.

## 4. Effects — 9 proposed families

| Selector | Family | License / defining intent |
|---|---|---|
| effects.multiline | [Monoton](https://github.com/google/fonts/tree/main/ofl/monoton) | OFL-1.1; Default candidate. Multiple clean parallel lines, contemporary reinterpretation of metalpress display lettering; not Tuscan, not generic retro. |
| effects.inline | [Alumni Sans Inline One](https://github.com/google/fonts/tree/main/ofl/alumnisansinlineone) | OFL-1.1; Bold condensed display with deliberately inset fine line; standalone related family. Intended for large size, not compact functional labeling. |
| effects.outline | [Londrina Outline](https://github.com/google/fonts/tree/main/ofl/londrinaoutline) | OFL-1.1; Open hollow letter silhouette, organic poster skeleton. Related Londrina Solid/Shadow/Sketch are not added as extra families. |
| effects.extruded | [Rampart One](https://github.com/google/fonts/tree/main/ofl/rampartone) | OFL-1.1; Outlined and shadowed 3D block letter geometry; strong spatial depth. Static font, not a 3D geometry model; full font ~3.72 MB, subset strategy/rights/render profiling pending. |
| effects.wireframe | [Tilt Prism](https://github.com/google/fonts/tree/main/ofl/tiltprism) | OFL-1.1; Variable wireframe prismatic storefront sign style. XROT and YROT each −45 to +45 degrees (default 0); static variable-font instances simulate perspective, not engine meshes. |
| effects.dotted | [Codystar](https://github.com/google/fonts/tree/main/ofl/codystar) | OFL-1.1; Letter bodies formed from individual dots (Light/Regular); decorative light/signage aesthetic, not fixed-segment numeric display. |
| effects.stitched | [Hovden Stitch](https://github.com/rsms/hovden-stitch) | OFL-1.1; Original cross-stitch letter shapes by Rasmus Andersson. Source UFO + exact original OTF and OFL. Uppercase-focused: 69/95 ASCII, all lowercase a–z absent; explicit caps-only usage, no silent text recasing or fake stitch output. |
| effects.motion | [Faster One](https://github.com/google/fonts/tree/main/ofl/fasterone) | OFL-1.1; Horizontal streaks express movement/speed inside outlines; font-defined, not motion blur applied to arbitrary text. |
| effects.sketch | [Fredericka the Great](https://github.com/google/fonts/tree/main/ofl/frederickathegreat) | OFL-1.1; Pencil-hatched drawn letter bodies with traditional serif skeleton; the designed interior drawing is primary, not actual personal handwriting. |

**Comparisons / engineering:** [Font Squirrel inline tag](https://www.fontsquirrel.com/fonts/list/tag/inline) includes Ostrich Sans Inline, Bungee, Fascinate, etc. [Ostrich Sans Inline](https://github.com/theleagueof/ostrich-sans) exact OFL and regular outline binary were inspected: the slim inline variant is attractive but both it and Alumni are tall condensed inline designs, so reserve Ostrich for final specimen comparison. Bungee is already display.block; its optional chromatic layers must not become duplicate primary families. [Tilt original interactive specimen](https://fonts.withgoogle.com/tilt) and [upstream source](https://github.com/googlefonts/Tilt-Fonts) demonstrate related Neon/Prism/Warp variants; select Prism only now. [Rampart upstream](https://github.com/fontworks-fonts/Rampart) describes 3D block style. Rubik Iso is a stepped oblique outline/shadow shape; reserve against actual prismatic wireframe and extruded block alternatives. Rubik Doodle Shadow and CabinSketch are comparison reserves, not additional sketch families. Kumar One Outline metadata states OFL but its observed Google directory lacked the exact OFL.txt; no admission without authoritative exact-license evidence. [Hovden Stitch original](https://github.com/rsms/hovden-stitch/tree/cadfbf97cc1e28b4515ea1e377ff9eda779ff9d2) is a particularly valuable small original font by Rasmus Andersson (designer of Inter), not an embroidery-machine font. Its OTF explicitly lacks lowercase glyph mappings; select for uppercase words only if source text/layout permits explicit capitalization. Don't silently capitalize names, use unsupported repertoire or claim fabric/embroidery generation. [Original OFL](https://github.com/rsms/hovden-stitch/blob/cadfbf97cc1e28b4515ea1e377ff9eda779ff9d2/LICENSE.txt) captured. Fine inlines, outlines, dots, strokes and stitched cross marks can disappear when downsampled or rasterized; evaluate bounds, min display size, contrast, overlapping glyphs, actual variable axes and export. Distinguish intrinsic effects from optional engine paint/stroke/shadow capabilities.

## 5. Tuscan (accepted new category) — 4 design candidates

| Selector | Family | License / defining intent |
|---|---|---|
| tuscan.inline | [Rye](https://github.com/google/fonts/tree/main/ofl/rye) | OFL-1.1; Default candidate. Detailed internal negative line plus active terminal/spur contours. Transfer from B05 deferred effects.inline comparison; never double count. |
| tuscan.split | [Sancreek](https://github.com/google/fonts/tree/main/ofl/sancreek) | OFL-1.1; Pronounced split/scalloped terminals and medial spurs, solid silhouettes without requiring inlines. Contemporary nineteenth-century poster wood type; primarily display capitals. |
| tuscan.shaded | [Ewert](https://github.com/google/fonts/tree/main/ofl/ewert) | OFL-1.1; Decorated leg/foot, contour/shade structure, markedly distinct relief-like construction. Based on Estonian graphic artist Olev Soans's cultural infographic maps; strong evidence this class is not restricted to Western Americana. Missing € and ẞ in tested file. |
| tuscan.spiked | [Arbutus](https://github.com/google/fonts/tree/main/ofl/arbutus) | OFL-1.1; Solid spiked/faceted medium-contrast slab forms, angular contour and terminals; a less elaborate and relatively compact Tuscan-inspired design. Source confirms American wood-type influence; a project-specific family placement based on anatomy, not universal taxonomic consensus. |

**Triangulation:** [Hamilton Wood Type Museum](https://woodtype.org/blogs/news/91-antique-tuscans-in-america) documents branching terminals, active contours, medial decoration and optional shading/fills, not a single outline effect. [Sancreek's original repository](https://github.com/googlefonts/sancreek) describes large nineteenth-century wood poster type; [Arbutus author's specimen](https://karolinalach.com/arbutus.html) describes faceted/spiked treatment. [Ewert package](https://github.com/google/fonts/tree/main/ofl/ewert) documents Estonian inspiration and ornamental feet. [Font Squirrel western tag](https://www.fontsquirrel.com/fonts/list/tag/western) includes Rye, Smokum, Arbutus, Peralta, Ultra; this label is broader than Tuscan. A direct rendered uppercase/number comparison of actual current files (Rye, Sancreek, Ewert, Smokum, Arbutus and Peralta) confirmed Rye's interior line, Sancreek's branched contours, Ewert's outline/shadow plus decorated leg, and Arbutus's spiked outline. Smokum and Peralta show primarily reverse-contrast/redistributed stroke weights in the inspected specimen, not the defining Tuscan terminal or medial ornament; reserve outside this class, despite cultural association/tags. Ultra already display.slab-vintage; no duplicate. All four recommended faces map 95/95 printable ASCII. Four candidates satisfy the user's minimum-three criterion; the user accepted all four and the 21-category taxonomy.

## 6. Exact license-bearing source evidence

The actual package metadata and license texts were inspected for Google Fonts selections; recorded Git blob IDs are evidence references, not final release or binary SHA-256 lock. Hovden direct author OFL and OTF inspected; DSEG tagged OFL and published release asset observed, archive not downloaded. No assumption of bundling from free commercial desktop use or Adobe Fonts catalog.

| Family | Repository package | License file Git blob | Binary filename(s) from metadata / selected upstream file |
|---|---|---|---|
| Rubik Distressed | [ofl/rubikdistressed](https://github.com/google/fonts/tree/main/ofl/rubikdistressed) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/rubikdistressed/OFL.txt) `1e2235d7815818ef7bddbb86da9727aa22c3b40f` | `RubikDistressed-Regular.ttf` |
| Special Elite | [apache/specialelite](https://github.com/google/fonts/tree/main/apache/specialelite) | [Apache-2.0](https://github.com/google/fonts/blob/main/apache/specialelite/LICENSE.txt) `d645695673349e3947e8e5ae42332d0ac3164cd7` | `SpecialElite-Regular.ttf` |
| Frijole | [ofl/frijole](https://github.com/google/fonts/tree/main/ofl/frijole) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/frijole/OFL.txt) `23481b303e4d8701968f0087866c165fecb878ed` | `Frijole-Regular.ttf` |
| Road Rage | [ofl/roadrage](https://github.com/google/fonts/tree/main/ofl/roadrage) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/roadrage/OFL.txt) `367a94c2ec355e1943ff992aa5326dfff368624d` | `RoadRage-Regular.ttf` |
| Oxanium | [ofl/oxanium](https://github.com/google/fonts/tree/main/ofl/oxanium) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/oxanium/OFL.txt) `38913c09407f12006ade3c8391bc3ad48fadc4ee` | `Oxanium[wght].ttf` |
| Orbitron | [ofl/orbitron](https://github.com/google/fonts/tree/main/ofl/orbitron) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/orbitron/OFL.txt) `91ede459e18c22d3f2ba7c27d925b49cc945abe4` | `Orbitron[wght].ttf` |
| Audiowide | [ofl/audiowide](https://github.com/google/fonts/tree/main/ofl/audiowide) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/audiowide/OFL.txt) `19bb4adffab57778a892f98e9552441208896226` | `Audiowide-Regular.ttf` |
| Press Start 2P | [ofl/pressstart2p](https://github.com/google/fonts/tree/main/ofl/pressstart2p) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/pressstart2p/OFL.txt) `22796dfe6e3784d69d255b0bf253e2b16f3281de` | `PressStart2P-Regular.ttf` |
| Tiny5 | [ofl/tiny5](https://github.com/google/fonts/tree/main/ofl/tiny5) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/tiny5/OFL.txt) `4e073c9a2b3f82812331ddd0dfcc5f2a07c27df7` | `Tiny5[BLED,JITT,ROND,wdth,wght].ttf`, `Tiny5-Italic[BLED,JITT,ROND,wdth,wght].ttf` |
| VT323 | [ofl/vt323](https://github.com/google/fonts/tree/main/ofl/vt323) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/vt323/OFL.txt) `bcb092f7e62f6e0455177e95e75cf8a6b822911f` | `VT323-Regular.ttf` |
| DSEG7 Classic | [v0.46 release asset](https://github.com/keshikan/DSEG/releases/tag/v0.46) | [OFL-1.1](https://github.com/keshikan/DSEG/blob/v0.46/DSEG-LICENSE.txt) `ad4c0bf52af7d90b4b91459964a991f50f262ed8` | `fonts-DSEG_v046.zip` asset listed, exact archive/binary pending; `src/DSEG7Classic-Regular.sfd` source listed |
| Rubik Glitch | [ofl/rubikglitch](https://github.com/google/fonts/tree/main/ofl/rubikglitch) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/rubikglitch/OFL.txt) `1e2235d7815818ef7bddbb86da9727aa22c3b40f` | `RubikGlitch-Regular.ttf` |
| Monoton | [ofl/monoton](https://github.com/google/fonts/tree/main/ofl/monoton) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/monoton/OFL.txt) `56f28066a07ca3bdf31c6b907a5bf086b535eb03` | `Monoton-Regular.ttf` |
| Alumni Sans Inline One | [ofl/alumnisansinlineone](https://github.com/google/fonts/tree/main/ofl/alumnisansinlineone) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/alumnisansinlineone/OFL.txt) `e741fecfea52b0b28d49bc25a5c38cca0ab00536` | `AlumniSansInlineOne-Regular.ttf`, `AlumniSansInlineOne-Italic.ttf` |
| Londrina Outline | [ofl/londrinaoutline](https://github.com/google/fonts/tree/main/ofl/londrinaoutline) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/londrinaoutline/OFL.txt) `b00b29b6354fc4bbd952263fdbdeb9ad9e2e92c8` | `LondrinaOutline-Regular.ttf` |
| Rampart One | [ofl/rampartone](https://github.com/google/fonts/tree/main/ofl/rampartone) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/rampartone/OFL.txt) `36507a2b7b734202f07f9f380e574c781c68513a` | `RampartOne-Regular.ttf` |
| Tilt Prism | [ofl/tiltprism](https://github.com/google/fonts/tree/main/ofl/tiltprism) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/tiltprism/OFL.txt) `46728e60a25e37aaf03feb54ec38f8e884118d58` | `TiltPrism[XROT,YROT].ttf` |
| Codystar | [ofl/codystar](https://github.com/google/fonts/tree/main/ofl/codystar) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/codystar/OFL.txt) `2f4b386d1252199b50ef3a674022e8675e303466` | `Codystar-Light.ttf`, `Codystar-Regular.ttf` |
| Hovden Stitch | [author repo](https://github.com/rsms/hovden-stitch/tree/cadfbf97cc1e28b4515ea1e377ff9eda779ff9d2) | [OFL-1.1](https://github.com/rsms/hovden-stitch/blob/cadfbf97cc1e28b4515ea1e377ff9eda779ff9d2/LICENSE.txt) `c8e4af32c7c3b37754ef8e862b541ce9cf54b40f` | `HovdenStitch-Regular.otf` (legacy TTF also present, not qualified) |
| Faster One | [ofl/fasterone](https://github.com/google/fonts/tree/main/ofl/fasterone) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/fasterone/OFL.txt) `18de4e0a71c5e508d7f104d0f84f90dbf3eb71dd` | `FasterOne-Regular.ttf` |
| Fredericka the Great | [ofl/frederickathegreat](https://github.com/google/fonts/tree/main/ofl/frederickathegreat) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/frederickathegreat/OFL.txt) `698fcc58f4871e0dc7972f3edf3bcc92a4eb234f` | `FrederickatheGreat-Regular.ttf` |
| Rye | [ofl/rye](https://github.com/google/fonts/tree/main/ofl/rye) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/rye/OFL.txt) `e9c1c5aa564f5a3bfbcf898acc7f857afcc2658c` | `Rye-Regular.ttf` |
| Sancreek | [ofl/sancreek](https://github.com/google/fonts/tree/main/ofl/sancreek) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/sancreek/OFL.txt) `f63470e31ef3782e6788ddf7192a2836bc3d61cc` | `Sancreek-Regular.ttf` |
| Ewert | [ofl/ewert](https://github.com/google/fonts/tree/main/ofl/ewert) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/ewert/OFL.txt) `da1e41d20d53af3f241f70b987a3b2b11ed5f504` | `Ewert-Regular.ttf` |
| Arbutus | [ofl/arbutus](https://github.com/google/fonts/tree/main/ofl/arbutus) | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/arbutus/OFL.txt) `a528482866d305c6fe07285384536fcea509e8b1` | `Arbutus-Regular.ttf` |

## 7. Direct binary checks and visual comparison

Enumerated Unicode cmap formats 4/12 on actual first regular/upright files (Unicode/Windows Unicode subtables). ASCII = U+0020–U+007E (95); German = ÄÖÜäöüßẞ€„“– (12); Greek = 69 common modern Greek forms. Mapping is not an assertion of semantic correctness, shaping, complete western/Greek support, or field-ready renderer qualification. fvar axes are read from the specific file, not assumed exposed by an application. DSEG excluded from measurement. FontTools + Pillow/FreeType specimens generated internally at common nominal size using the actual files for the six grunge comparison faces, six Tuscan comparison faces and six effects comparison faces. Visual inspection was for high-level contours and comparison, not full cross-renderer qualification; no specimen files, font data or lock changes committed. Use shared and cap-height-normalized samples in next qualification phase.

| Family | Binary Git blob | Bytes | ASCII | German | Greek | fvar axes |
|---|---|---:|---|---|---:|---|
| Rubik Distressed | `55f00caf35963698eaaafa583fb5509213c52c5d` | 892544 | 95/95 | 11/12 (missing ẞ) | 0/69 | — |
| Special Elite | `6654876f95f11cb2b55c7c4254727ef68dbea74c` | 166180 | 95/95 | 11/12 (missing ẞ) | 1/69 | — |
| Frijole | `954cb3111a3616383825a2e9a08368534812d455` | 227836 | 95/95 | 11/12 (missing ẞ) | 0/69 | — |
| Road Rage | `9c5a566fa1c7675319c37b68a60780fef88eeb93` | 427472 | 95/95 | 12/12 | 3/69 | — |
| Oxanium | `ead485c7bf517197db91ef657614ac37d8007775` | 43536 | 95/95 | 12/12 | 1/69 | wght 200..800 (default 200) |
| Orbitron | `1fc54ce7116a6ec549f37358466bcc92f9a72c33` | 38576 | 94/95 (missing ^) | 10/12 (missing ẞ„) | 0/69 | wght 400..900 (default 400) |
| Audiowide | `8b50bedc0f99bcfcb5686a3dbeb5b51d1c0190d5` | 69916 | 95/95 | 11/12 (missing ẞ) | 0/69 | — |
| Press Start 2P | `39adf42efa597906e53be689474ac82214112124` | 118204 | 95/95 | 11/12 (missing ẞ) | 69/69 | — |
| Tiny5 | `2778c1de3671ebc707cb768b98bfa4dfb85f54c1` | 433432 | 95/95 | 12/12 | 69/69 | wght 100..900 (default 400); wdth 50..200 (default 100); ROND 0..100 (default 0); BLED 0..100 (default 0); JITT 0..100 (default 0) |
| VT323 | `afa69098f15bf64849d397f133d9467486904053` | 153116 | 95/95 | 12/12 | 4/69 | — |
| DSEG7 Classic | pending | — | — | — | — | — |
| Rubik Glitch | `01399b166924f94c2ccf42d781835962c324aac1` | 407304 | 95/95 | 11/12 (missing ẞ) | 0/69 | — |
| Monoton | `944605ab00a53341dc7d38d3c63ddfad418c0058` | 51604 | 95/95 | 11/12 (missing ẞ) | 3/69 | — |
| Alumni Sans Inline One | `44d06f5f1ec44a01a0863db0aa0afef0c39ae7b6` | 133088 | 95/95 | 12/12 | 2/69 | — |
| Londrina Outline | `1cb14490f65a4652a6e005f3fe0ec47d35fed00f` | 167112 | 95/95 | 11/12 (missing ẞ) | 0/69 | — |
| Rampart One | `10ec966a4e51f8d6cfe3f490ca1c13f03aa951c1` | 3722352 | 95/95 | 11/12 (missing ẞ) | 48/69 | — |
| Tilt Prism | `711d0262388a7adb63c73754a9558968dc1c22b0` | 1049672 | 95/95 | 12/12 | 0/69 | XROT -45..45 (default 0); YROT -45..45 (default 0) |
| Codystar | `234830b9bc4fe285daefbea3caaba485678982fa` | 106500 | 95/95 | 11/12 (missing ẞ) | 0/69 | — |
| Hovden Stitch | `d0fd12b8621fdbfe38a0e6a8c6e70761c45c3b3c` | 29816 | 69/95 (missing a–z) | 5/12 (missing äöüẞ€„“) | 0/69 | — |
| Faster One | `3d1bd2bb2006d19ff460559c772f24dbfaa21c96` | 94044 | 95/95 | 11/12 (missing ẞ) | 4/69 | — |
| Fredericka the Great | `fd108a3bb1c22a4470a613b7182c676b74953ed3` | 486016 | 95/95 | 11/12 (missing ẞ) | 0/69 | — |
| Rye | `f539f0960133f00d4ad13d06bd58891130ca555a` | 183244 | 95/95 | 11/12 (missing ẞ) | 1/69 | — |
| Sancreek | `99bee9f58edfb49c48bedf25268356af1e2cfdcb` | 93252 | 95/95 | 12/12 | 2/69 | — |
| Ewert | `a55d5c3d2261985392f8c4673f58abab88fb86e3` | 70752 | 95/95 | 10/12 (missing ẞ€) | 1/69 | — |
| Arbutus | `b93ca7142461cafa076ad8a407bb32a7a0c7d145` | 80964 | 95/95 | 11/12 (missing ẞ) | 4/69 | — |

**Reserve evidence (not part of accepted counts):**

| Family | Binary blob | Bytes | License blob / note |
|---|---|---:|---|
| rubikdirt | `5c8858a71b57f24c6fe10fe0ca327ef775a07dbb` | 1492292 | `1e2235d7815818ef7bddbb86da9727aa22c3b40f` comparison only |
| rubikburned | `3a0b584748afd5cc4141aad500fce7b0a72fae8a` | 605348 | `1e2235d7815818ef7bddbb86da9727aa22c3b40f` comparison only |
| rubikbrokenfax | `80a8653f04353316f7bbd83c605fb4ebdbaea187` | 495004 | `1e2235d7815818ef7bddbb86da9727aa22c3b40f` comparison only |
| rubikiso | `50df2a4638186028bffa6076b6d17bf407ac5ef1` | 132376 | `1e2235d7815818ef7bddbb86da9727aa22c3b40f` comparison only |
| rubikdoodleshadow | `bb93afc8333553a1586b4862540dcdfd1372b67a` | 1361560 | `1e2235d7815818ef7bddbb86da9727aa22c3b40f` comparison only |
| silkscreen | `8caff819d666217fe8240ede768ef86d086b453b` | 32220 | `3dd7cfb722960e05a39c20cc0f0c9a4f43f55848` comparison only |
| ostrichinline | `fc15360ffc69c673015631a08ae8e113c843c22a` | 22020 | `b227c0a087dc4ba67904f2838faffdddbf92f156` comparison only |
| smokum | `dd825aa182b435cefe2e270e361d254d51eca8d0` | 63080 | `d645695673349e3947e8e5ae42332d0ac3164cd7` comparison only |
| peralta | `b0bf23a019283dd0ab52c9c07c4d3bb38d101c98` | 59600 | `75fa184c9d252610d026bd175a637058967cf157` comparison only |

## 8. Next

User accepted the B06 list and Tuscan as the 21st class, so update R1 prose and JSON together, not existing runtime bindings. The user also confirmed the [Stamp follow-up](Typography-Catalog-Review-B06-Stamp.md): no primary Stamp category, retain grunge.stamp, and reserve Postmark and Seal for graphic compositions. See the [separate seal spike](Typography-Catalog-Review-B06-Seal-Spike.md) for two additional Effects candidates awaiting review. B07 math, emoji and language next; afterward compare common multi-family specimens, confirm category defaults, pairings and actual qualification/resource admission. No font resources, runtime selectors, source lock, CI or release changes made for this review.
