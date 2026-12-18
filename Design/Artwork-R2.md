# ART-R2 — Japanese Seasons and Alpine Reverie

**Candidate, 2026-12-17.** Additive asset-only wave building on ART-R0 and ART-R1.
No Swift API, default resource bundle, existing image or schema changes.

| Edition | Seasonal profile | Months | Delivery bytes | Minimum recorded contrast |
| --- | --- | ---: | ---: | ---: |
| [Japanese Seasons](../Assets/SeasonalHeaders/japanese-seasons/v1/README.md) | temperate-japan-seasonal-landscapes | 12 | 4,456,650 | 6.898:1 |
| [Alpine Reverie](../Assets/SeasonalHeaders/alpine-reverie/v1/README.md) | european-alpine-landscapes | 12 | 7,016,742 | 5.791:1 |

Together with ART-R0/R1: five editions, 60 distinct monthly candidate assets,
25,351,027 delivery JPEG bytes (previews and metadata excluded).
These are stylized Northern Hemisphere artistic profiles; not calendar locale,
phenology, geography, weather or astronomical predictions. The consumer must
explicitly select the edition and Gregorian month of its reference date.

## Presentation

Both editions use the existing `rhoe.artwork-edition.v2` schema and ART-R1
per-asset presentation contract. All 24 artworks are light-tone, use
`#282D25` ink, and retain original 2172 × 724 pixels, opaque RGB JPEG
(quality 92, 4:4:4, embedded sRGB ICC). No embedded titles.
Prefer contain, not center cropping; if title bounds do not fit, place the title
outside the art or use the no-art fallback. System light/dark theme does not
override the recommended title color.

Normalized, top-left, y-down title-safe rectangles. The default is
(x=.34, y=.20, width=.32, height=.60); these six measured exceptions preserve
the unmodified imagery:

| Edition | Month | x | y | width | height |
| --- | --- | ---: | ---: | ---: | ---: |
| Japanese Seasons | Jan | .36 | .25 | .28 | .50 |
| Japanese Seasons | Apr | .34 | .30 | .32 | .40 |
| Japanese Seasons | Oct | .34 | .26 | .32 | .48 |
| Alpine Reverie | Apr | .34 | .26 | .32 | .48 |
| Alpine Reverie | Aug | .34 | .26 | .32 | .48 |
| Alpine Reverie | Oct | .34 | .30 | .32 | .40 |

Do not infer an edition-wide rectangle; always read the asset metadata.
All covered pixels of each decoded delivery JPEG were checked against its ink,
including flooring lower and ceiling upper pixel bounds; minimum >= 4.5:1.
The provided title-preview images illustrate one English serif rendering; they
are not artwork assets or production typography specifications.

## Custody and qualification

Each artwork was generated individually with the edition's own original style
anchor (April Japanese Seasons, July Alpine Reverie); no external image sources.
Original untagged RGB PNG masters are retained separately; manifests record
source SHA-256, delivery SHA-256 and exact delivery byte count. One November
Japanese Seasons generation had no exported result; it was retried with the
same recorded prompt. Only the successful source is inventoried.
Preview sheets and prompt records accompany both candidates.

Run:
```sh
python3 -B Tools/verify_artwork_catalog_r2.py
python3 -B Tools/verify_artwork_catalog_r2.py --pixel-proof --schema
```

The latter requires Pillow and jsonschema. It replays all 60 delivery JPEGs,
dimensions, ICC, SHA-256, schema, month identity, exact directory inventory,
frozen title treatment, contrast witnesses, and combined uniqueness.
Source hashes attest to the source files during packaging; the verifier
does not reconstruct or fetch the undistributed PNG masters.

The ART-R1 verifier's default profiles are unchanged; ART-R2 uses explicit
profile/rectangle arguments. Candidate-only: maintainer art and license review,
consumer-specific typography, layout, accessibility and print qualification
remain outside this wave. Swift tests are not required for this asset-only
change and were not run. No automatic inclusion in SwiftPM.
