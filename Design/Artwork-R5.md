# ART-R5 — Seasons of Nature

**Candidate, 2026-12-17.** Additive asset-only wave building on ART-R0,
ART-R1, ART-R2, ART-R3 and ART-R4. No changes to Swift APIs, default
resource bundles, previous artwork or schemas.

| Edition | Seasonal profile | Months | Delivery bytes | Minimum recorded contrast |
| --- | --- | ---: | ---: | ---: |
| [The Old Apple Tree](../Assets/SeasonalHeaders/old-apple-tree/v1/README.md) | temperate-european-orchard-tree-cycle | 12 | 6,822,367 | 7.591:1 |
| [The Woodland Brook](../Assets/SeasonalHeaders/woodland-brook/v1/README.md) | temperate-european-woodland-brook-cycle | 12 | 8,303,086 | 6.186:1 |

Together with the previous waves: eleven editions, 132 distinct monthly
candidate assets, 66,311,976 delivery JPEG bytes (previews and metadata
excluded). The profiles are artistic interpretations of a temperate
Central European year, not predictions, local phenology or hydrological
data. The consumer explicitly selects an edition and Gregorian reference
month.

## Fixed-scene seasonal cycle

Each January artwork is the sole visual reference for the eleven
subsequent seasonal edits of that scene. Unlike a gallery of unrelated
seasonal motifs, each edition uses a recognizable recurring viewpoint,
consistent landmark arrangement and changing seasonal state:

- Apple tree: prominent forked trunk, low arched branch, small stone at
  the foot, distant rolling hills; dormant winter, buds, blossom,
  leaves, fruit, golden autumn and renewed snow.
- Woodland brook: winding small stream, foreground cascade, left-bank
  boulder, right-bank fallen log and pair of birches; ice, snowmelt,
  spring growth, summer ferns, shallow water, amber reflections and frost.

Both twelve-month title specimens were visually reviewed as sequences.
This is generative painterly continuity, not pixel-locked geometry,
a measured landmark registration proof, or a deterministic animation.
Minor differences in painted contours, texture, detail and light are
intentional/acceptable for this decorative use.

## Presentation

Both editions use the existing `rhoe.artwork-edition.v2` schema and
ART-R1 per-asset presentation contract, light artwork with `#282D25`
ink. All 24 artworks retain original 2172 × 724 pixels, opaque RGB JPEG
(quality 92, 4:4:4, embedded sRGB ICC). No embedded titles.

The normalized, top-left, y-down title-safe rectangle is intentionally
constant for all twelve months within each edition so the heading does
not move between months. The apple tree rectangle moves right of the
tree canopy, the brook rectangle moves up from the changing waterline.
Both are explicit overrides of the established default light rectangle
(x=.34, y=.20, width=.32, height=.60).

| Edition (all 12 months) | x | y | width | height |
| --- | ---: | ---: | ---: | ---: |
| The Old Apple Tree | .39 | .20 | .34 | .48 |
| The Woodland Brook | .36 | .20 | .28 | .34 |

Always read the per-asset metadata; system theme does not override
recommended ink. Prefer contain, not center cropping. If localized title
bounds do not fit, place the title outside art or use the no-art fallback.
All covered pixels of each decoded delivery JPEG were checked against
the ink, including floor/ceil pixel bounds. The existing threshold of
4.5:1 remains unchanged, with the additional ART-R5 design margin of
5.0:1. Title-preview sheets illustrate one English serif rendering; they
are not selectable assets or production typography specifications.

## Custody and qualification

All 24 artworks are individually generated using built-in ImageGen:
two independent January paintings and twenty-two edits using their
respective January masters. No external reference images. Original
untagged RGB PNG masters are retained separately; manifests record source
and delivery SHA-256, exact delivery bytes, and per-asset title treatment.
Verbatim prompt records are provenance, not deterministic recipes.

Run:

```sh
python3 -B Tools/verify_artwork_catalog_r5.py
python3 -B Tools/verify_artwork_catalog_r5.py --pixel-proof --schema
```

The latter requires Pillow and jsonschema and replays all 132 delivery
JPEGs, dimensions, ICC, SHA-256, schema, month identity, exact directory
inventory, frozen title treatment, contrast witnesses and combined
uniqueness. Source hashes attest to the source files during packaging;
the verifier does not reconstruct or fetch the undistributed PNG masters.

Prior artwork, catalogs and verification contracts remain unchanged.
Candidate-only: maintainer art and license review, consumer-specific
typography, layout, accessibility and print qualification remain outside
this wave. Swift tests were not run for this asset-only change. No
automatic inclusion in SwiftPM.
