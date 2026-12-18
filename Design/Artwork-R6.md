# ART-R6 — The Twelve Faces of Fuji

**Candidate, 2026-12-17.** Additive asset-only wave building on ART-R0
through ART-R5. No Swift API, default resource bundle, previous artwork or
schema changes.

| Edition | Seasonal profile | Months | Delivery bytes | Minimum recorded contrast |
| --- | --- | ---: | ---: | ---: |
| [The Twelve Faces of Fuji](../Assets/SeasonalHeaders/twelve-faces-of-fuji/v1/README.md) | central-japan-fuji-kawaguchiko-cycle | 12 | 8,715,570 | 8.232:1 |

Together with previous waves: twelve editions, 144 distinct monthly
candidate assets, 75,027,546 delivery JPEG bytes (previews and metadata
excluded).

## Fixed-scene seasonal cycle

富士山の四季 (Fujisan no shiki) — the four seasons of Mount Fuji.
This is an original painterly interpretation inspired by Lake Kawaguchi
and local central Japanese seasons, not a reconstruction of a surveyed
viewpoint or a prediction of dates or weather. The original January
painting is the sole reference image for each of the eleven subsequent
seasonal edits. Recurring visual anchors: the centered volcanic silhouette,
two foreground cherry-tree trunks, shore stones, far ridges, wooded
headland and lake reflection.

The seasonal design follows local inspiration: winter summit snow and
shore frost; early spring buds; cherry blossom around April; May leaf
green; June tsuyu rain haze; summer mountain with little or no snow;
autumn foliage and returning summit snow. November features red and gold
foliage. The actual blossom, rainfall, snow cover and leaf-color timing
vary by year and elevation; Fuji is not always visible. The cycle
intentionally keeps it visible in each illustration.

Seasonal reference reading (consulted 2026-12-17; not image references):

- Japan National Tourism Organization, [Spring in Japan’s National Parks](https://www.japan.travel/national-parks/plan-your-visit/guides-and-stories/spring-in-japans-national-parks/).
- Japan National Tourism Organization, [Seasons and Climate](https://www.japan.travel/national-parks/plan-your-visit/seasons-and-climate/).
- [Lake Kawaguchiko in November](https://lake-kawaguchiko.com/pages/kawaguchiko-in-november/).

The twelve-month previews were visually reviewed as a sequence.
Illustration continuity is painterly, not exact pixel registration,
geographic evidence or deterministic animation.

## Presentation

Existing `rhoe.artwork-edition.v2` schema, light artwork with
`#282D25` ink, opaque 2172 × 724 RGB 3:1 JPEG (quality 92, 4:4:4,
embedded sRGB ICC). No embedded titles. All months share a fixed
upper-right sky title-safe rectangle, distinct from the central
mountain silhouette:

| x | y | width | height |
| ---: | ---: | ---: | ---: |
| .65 | .12 | .17 | .28 |

Rectangles are normalized, top-left, y-down; always read per-asset
metadata. This is intentionally narrower than the usual central default
so the mountain is never covered by the title. All covered pixels in
each decoded delivery JPEG are evaluated against the suggested ink,
with the existing 4.5:1 qualification minimum and the additional
5.0:1 design margin. Prefer contain, not center cropping; if localized
text does not fit, place it outside the art or use the no-art fallback.

## Optional Japanese title specimen

`japanese-titles.json` is separate, candidate presentation metadata,
not an extension to the existing artwork schema. It defines
Gregorian month titles 一月 through 十二月 (ja-JP; Kanji, upright,
top-to-bottom, single vertical column). Japanese has three principal
scripts, Kanji, Hiragana and Katakana; the month specimen uses Kanji.
The title-preview JPEG is typography only, rendered with locally
available Hiragino Mincho ProN W3; not bespoke brush calligraphy.
The font binary is not bundled, and the renderer is not required to
use that font. No artificial lettering, fake seals or baked-in words
appear in the delivery images. The metadata and preview are optional
specimens, not selectable art or production vertical text layout.
Actual Japanese typographic and fallback behavior must be qualified
by the consuming renderer. The English title sheet is likewise a
specimen.

## Custody and qualification

Twelve individually generated original ImageGen PNG masters (one
January anchor, eleven seasonal edits). No external image references.
Original RGB PNGs retained separately; manifests record source and
delivery SHA-256, exact delivery size and per-asset title treatment.
Verbatim prompts are provenance, not deterministic recipes.

```sh
python3 -B Tools/verify_artwork_catalog_r6.py
python3 -B Tools/verify_artwork_catalog_r6.py --pixel-proof --schema
```

The latter requires Pillow and jsonschema. Replays all 144 delivery
JPEGs, dimensions, ICC, SHA-256, schema, month identity, exact directory
inventory, frozen title treatment, contrast witnesses, combined
uniqueness and Japanese specimen metadata/preview dimensions and ICC.
Source hashes attest to the source files during packaging; the verifier
does not reconstruct or fetch the undistributed PNG masters.

Candidate-only: prior artwork, catalogs and verification contracts remain
unchanged. Maintainer art and license review, consumer-specific typography,
layout, accessibility and print qualification remain open. No Swift code
changes or Swift tests. No automatic inclusion in SwiftPM.
