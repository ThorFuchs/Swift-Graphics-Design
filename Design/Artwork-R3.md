# ART-R3 — Mediterranean Light and Art Nouveau Seasons

**Candidate, 2026-12-17.** Additive asset-only wave building on ART-R0,
ART-R1 and ART-R2. No Swift API, default resource bundle, existing image or
schema changes.

| Edition | Seasonal profile | Months | Delivery bytes | Minimum recorded contrast |
| --- | --- | ---: | ---: | ---: |
| [Mediterranean Light](../Assets/SeasonalHeaders/mediterranean-light/v1/README.md) | mediterranean-seasonal-landscapes | 12 | 6,725,465 | 6.198:1 |
| [Art Nouveau Seasons](../Assets/SeasonalHeaders/art-nouveau-seasons/v1/README.md) | temperate-art-nouveau-seasonal-motifs | 12 | 6,885,405 | 5.539:1 |

Together with ART-R0/R1/R2: seven editions, 84 distinct monthly candidate
assets, 38,961,897 delivery JPEG bytes (previews and metadata excluded).
The seasonal motifs are stylized Northern Hemisphere artistic interpretations;
not calendar locale, phenology, geographic or meteorological predictions.
The consumer explicitly selects an edition and Gregorian reference month.

## Presentation

Both editions use the existing `rhoe.artwork-edition.v2` schema and ART-R1
per-asset presentation contract. All 24 artworks are light-tone, use
`#282D25` ink, and retain original 2172 × 724 pixels, opaque RGB JPEG
(quality 92, 4:4:4, embedded sRGB ICC). No embedded titles.
Prefer contain, not center cropping; if title bounds do not fit, position the
title outside the art or use the no-art fallback. System theme does not override
the recommended title color.

Normalized, top-left, y-down title-safe rectangles. The default is
(x=.34, y=.20, width=.32, height=.60). Five measured exceptions preserve the
unchanged imagery and provide an additional ART-R3 design margin of >=5.0:1.
The schema and minimum established qualification threshold of 4.5:1 remain
unchanged.

| Edition | Month | x | y | width | height |
| --- | --- | ---: | ---: | ---: | ---: |
| Mediterranean Light | Jul | .34 | .30 | .32 | .40 |
| Mediterranean Light | Aug | .34 | .25 | .32 | .50 |
| Mediterranean Light | Oct | .34 | .25 | .32 | .50 |
| Art Nouveau Seasons | Jun | .34 | .25 | .32 | .50 |
| Art Nouveau Seasons | Oct | .34 | .25 | .32 | .50 |

Do not infer an edition-wide rectangle; always read the asset metadata.
All covered pixels of each decoded delivery JPEG were checked against its ink,
including flooring lower and ceiling upper pixel bounds.
The title-preview sheets illustrate one English serif rendering; they are not
selectable artwork assets or production typography specifications.

## Custody and qualification

Each artwork was generated individually using the built-in ImageGen tool,
with each edition's original style anchor (June Mediterranean Light; April
Art Nouveau Seasons). No external reference images; Art Nouveau is a broad
historical style, not a reconstruction of any specific artwork.
Original untagged RGB PNG masters are retained separately; manifests record
source SHA-256, delivery SHA-256 and exact delivery byte count. Prompts are
recorded in each edition directory; preview sheets accompany both candidates.

Run:
```sh
python3 -B Tools/verify_artwork_catalog_r3.py
python3 -B Tools/verify_artwork_catalog_r3.py --pixel-proof --schema
```

The latter requires Pillow and jsonschema. It replays all 84 delivery JPEGs,
dimensions, ICC, SHA-256, schema, month identity, exact directory inventory,
frozen title treatment, contrast witnesses, and combined uniqueness.
Source hashes attest to the source files during packaging; the verifier
does not reconstruct or fetch the undistributed PNG masters.

The ART-R0/R1/R2 verification contracts and outputs are unchanged.
Candidate-only: maintainer art and license review, consumer-specific typography,
layout, accessibility and print qualification remain outside this wave.
Swift tests were not run for this asset-only change. No automatic inclusion
in SwiftPM.
