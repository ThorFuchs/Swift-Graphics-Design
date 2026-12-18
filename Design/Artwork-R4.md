# ART-R4 — Woodland Whispers and Celestial Nocturne

**Candidate, 2026-12-17.** Additive asset-only wave building on ART-R0,
ART-R1, ART-R2 and ART-R3. No Swift API, default resource bundle,
existing artwork or schema changes.

| Edition | Seasonal profile | Months | Delivery bytes | Minimum recorded contrast |
| --- | --- | ---: | ---: | ---: |
| [Woodland Whispers](../Assets/SeasonalHeaders/woodland-whispers/v1/README.md) | temperate-european-woodland-motifs | 12 | 8,394,342 | 5.358:1 |
| [Celestial Nocturne](../Assets/SeasonalHeaders/celestial-nocturne/v1/README.md) | north-hemisphere-decorative-celestial-motifs | 12 | 3,830,284 | 17.964:1 |

Together with ART-R0/R1/R2/R3: nine editions, 108 distinct monthly
candidate assets, 51,186,523 delivery JPEG bytes (previews and metadata
excluded). Both profiles are stylized Northern Hemisphere artistic
interpretations. They are neither biological nor astronomical data,
star charts, predictions, ephemerides, or calculated lunar phases.
The consumer explicitly selects an edition and Gregorian reference month.

## Presentation

Both editions use the existing `rhoe.artwork-edition.v2` schema and ART-R1
per-asset presentation contract. Woodland Whispers is light-tone with
`#282D25` ink; Celestial Nocturne is dark-tone with `#F8FAFC` ink.
All 24 artworks retain original 2172 × 724 pixels, opaque RGB JPEG
(quality 92, 4:4:4, embedded sRGB ICC). No embedded titles.
Prefer contain, not center cropping; if title bounds do not fit, position the
title outside the art or use the no-art fallback. System theme does not override
the recommended title color.

Normalized, top-left, y-down title-safe rectangles. The default light
rectangle is (x=.34, y=.20, width=.32, height=.60); the default dark
rectangle is (x=.34, y=.20, width=.32, height=.50).
All 12 Celestial Nocturne assets use the default dark rectangle.
Eight Woodland Whispers exceptions preserve the selected artwork and
provide an ART-R4 design margin of >=5.0:1; the schema and established
minimum qualification threshold of 4.5:1 remain unchanged.

| Edition | Month | x | y | width | height |
| --- | --- | ---: | ---: | ---: | ---: |
| Woodland Whispers | Jan | .34 | .30 | .32 | .40 |
| Woodland Whispers | Apr | .36 | .30 | .28 | .40 |
| Woodland Whispers | May | .34 | .25 | .32 | .50 |
| Woodland Whispers | Jul | .34 | .30 | .32 | .40 |
| Woodland Whispers | Aug | .34 | .25 | .32 | .50 |
| Woodland Whispers | Sep | .34 | .25 | .32 | .50 |
| Woodland Whispers | Oct | .36 | .30 | .28 | .40 |
| Woodland Whispers | Nov | .36 | .20 | .28 | .60 |

Do not infer an edition-wide rectangle; always read the asset metadata.
All covered pixels of each decoded delivery JPEG were checked against its ink,
including flooring lower and ceiling upper pixel bounds.
The title-preview sheets illustrate one English serif rendering; they are not
selectable artwork assets or production typography specifications.

## Custody and qualification

Each artwork was generated individually using the built-in ImageGen tool,
with each edition's original style anchor (October Woodland Whispers;
August Celestial Nocturne). No external reference images.
A second June Woodland Whispers candidate was generated to enlarge its
title-safe clearing; only the selected final candidate is inventoried.
Original untagged RGB PNG masters are retained separately; manifests record
source SHA-256, delivery SHA-256 and exact delivery byte count. Prompts are
recorded in each edition directory; preview sheets accompany both candidates.

Run:
```sh
python3 -B Tools/verify_artwork_catalog_r4.py
python3 -B Tools/verify_artwork_catalog_r4.py --pixel-proof --schema
```

The latter requires Pillow and jsonschema. It replays all 108 delivery JPEGs,
dimensions, ICC, SHA-256, schema, month identity, exact directory inventory,
frozen title treatment, contrast witnesses, and combined uniqueness.
Source hashes attest to the source files during packaging; the verifier
does not reconstruct or fetch the undistributed PNG masters.

The ART-R0/R1/R2/R3 verification contracts and outputs are unchanged.
Two ART-R3 edition README cross-references were corrected to point to
their own ART-R3 contract, not ART-R2. No prior image or manifest changes.
Candidate-only: maintainer art and license review, consumer-specific typography,
layout, accessibility and print qualification remain outside this wave.
Swift tests were not run for this asset-only change. No automatic inclusion
in SwiftPM.
