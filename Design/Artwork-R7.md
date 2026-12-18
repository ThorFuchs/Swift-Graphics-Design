# ART-R7 — The Seasonal Harvest

**Candidate, 2026-12-17.** Additive asset-only wave building on ART-R0
through ART-R6. No Swift API, default resource bundle, prior artwork or
schema changes.

| Edition | Seasonal profile | Months | Delivery bytes | Minimum recorded contrast |
| --- | --- | ---: | ---: | ---: |
| [The Seasonal Harvest](../Assets/SeasonalHeaders/seasonal-harvest/v1/README.md) | central-europe-produce-seasonal-associations | 12 | 6,137,576 | 8.083:1 |

Together with previous waves: thirteen editions, 156 distinct monthly
candidate assets, 81,165,122 delivery JPEG bytes (previews and metadata
excluded).

## Botanical still-life cycle

Twelve independent botanical watercolor compositions, each with a
single produce motif as the focus. No exterior landscape, no container
or table scene, no text. A larger left arrangement and a smaller right
counterpart flank soft cotton-paper grain and a luminous central
pastel wash. The wash is inspired by the colors of the produce itself.
The January blood-orange painting was the sole shared visual style and
composition reference; unlike ART-R5/R6, these are independent motifs,
not fixed-scene seasonal edits.

| Month | Motif | Intended color family | Editorial association |
| --- | --- | --- | --- |
| January | Blood orange | Terracotta / apricot / coral | Imported winter citrus |
| February | Pear | Sage / ivory | Winter storage fruit |
| March | Lemon | Buttercream / lemon | Imported citrus |
| April | Rhubarb | Pink / spring green | Spring produce |
| May | Strawberry | Strawberry red / pale rose | Late spring anticipation |
| June | Cherry | Burgundy / blush | Early summer |
| July | Apricot | Apricot / peach | Summer stone fruit |
| August | Watermelon | Mint / coral | Hot high summer |
| September | Grapevine | Purple / lavender | Vintage and autumn harvest |
| October | Apple | Red / gold | Orchard harvest |
| November | Pumpkin | Orange / saffron | Late autumn and storage |
| December | Walnut | Walnut brown / champagne | Autumn harvest, stored nuts and winter tradition |

The mapping is a Central European-inspired **artistic and culinary
association** including regional harvest, imported produce, storage and
tradition. It is not a strictly local harvest calendar, agricultural
data, shopping guidance, or a claim that all produce is harvested
domestically in the assigned month. General background references
consulted 2026-12-17 (not visual references): [BZfE Saisonkalender](https://www.bzfe.de/fileadmin/resources/Einfache_Sprache/3488_2024_Saisonkalender_Ansicht.pdf)
and [Verbraucherzentrale seasonal produce](https://www.verbraucherzentrale.de/wissen/lebensmittel/gesund-ernaehrung/welches-gemuese-hat-im-september-saison-98139).

## Presentation

Existing `rhoe.artwork-edition.v2` schema, light artwork with
`#282D25` ink, opaque 2172 × 724 RGB 3:1 JPEG (quality 92, 4:4:4,
embedded sRGB ICC). No embedded titles. All twelve images use the
standard light rectangle, intentionally identical across the months:

| x | y | width | height |
| ---: | ---: | ---: | ---: |
| .34 | .20 | .32 | .60 |

Coordinates are normalized, top-left, y-down; always read the per-asset
metadata. All covered pixels in each decoded delivery JPEG are evaluated
against the ink, with the established 4.5:1 qualification minimum and
additional 5.0:1 design margin. Prefer contain, not center cropping; if
localized text does not fit, position it outside the art or use the
no-art fallback. Title preview is an illustrative specimen, not
selectable art or production typography.

## Custody and qualification

Twelve selected individually generated original ImageGen PNG masters
(one January anchor, eleven style-reference compositions; one targeted
November regeneration corrected the first candidate's tendril to preserve
the standard rectangle). No external image references. All source
PNGs including the unselected November candidate retained separately.
Manifests record source and delivery SHA-256, exact delivery size and
per-asset title treatment. Prompt records are provenance, not
deterministic recipes. The title-preview sheet was visually reviewed
as a sequence; decorative fruit paintings are not scientific botanical
plates.

```sh
python3 -B Tools/verify_artwork_catalog_r7.py
python3 -B Tools/verify_artwork_catalog_r7.py --pixel-proof --schema
```

The latter requires Pillow and jsonschema. Replays all 156 delivery
JPEGs, dimensions, ICC, SHA-256, schema, month identity, exact directory
inventory, frozen title treatment, contrast witnesses, combined
uniqueness and ART-R6 Japanese specimen metadata/preview dimensions
and ICC. Source hashes attest to the source files during packaging; the
verifier does not reconstruct or fetch the undistributed PNG masters.

Candidate-only: prior artwork, catalogs and verification contracts remain
unchanged. Maintainer art and license review, consumer-specific typography,
layout, accessibility and print qualification remain open. No Swift code
changes or Swift tests. No automatic inclusion in SwiftPM.
