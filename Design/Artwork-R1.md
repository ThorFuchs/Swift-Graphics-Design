# ART-R1 — Per-artwork presentation contract

Status: candidate, additive to [ART-R0](Artwork.md). No alteration of the
Botanical Watercolor v1 catalog, its JPEG bytes, or its v1 schema. ART-R1
introduces a separate [v2 schema](artwork-edition.v2.schema.json) and two complete
editions (each edition is version 1.0.0). The core Swift package and default
bundle remain unchanged.

**Presentation update (2026-12-17):** [artwork-first policy](Artwork-Presentation.md)
now governs defaults. Existing titleTreatment metadata remains valid for
an explicit exceptional overlay only; default semantic headings are external.

## Semantics

All ART-R0 selection, identity, distribution, locality, decorative accessibility
and no-art fallback rules continue. A v1 consumer must reject an unrecognized
schema instead of silently assigning a v1 default. An ART-R1 consumer selects
an exact edition/version/month; it recognizes v1 and v2 explicitly.

In v1, the title-safe rectangle, theme and text color are edition-wide.
In v2, these are removed from edition presentation and replaced by mandatory
`assets[].titleTreatment`:

| Field | Meaning |
| --- | --- |
| `artworkTone` | `light` or `dark` describes the artwork title area, not device appearance. |
| `foregroundColor` | Explicit proof/recommended encoded-sRGB RGB ink. V2 candidate: #282D25 on light art, #F8FAFC on dark art. |
| `titleSafeRect` | Exact normalized top-left/y-down rectangle; positive width/height and fully inside the artwork. |

`presentation.titleTreatmentPolicy` is exactly `per-asset`. There is no implicit
edition default, system-theme substitution, sampling heuristic or fallback to
another asset. An application can place a separate localized title within the
rectangle after proportional fitting, using the specified foreground and its
own semantic type system. If it cannot keep the full title in bounds or verify
readability, render it separately or omit the artwork. Do not recolor the
artwork or invert the asset on theme changes.

### Frozen profiles

- **Nordic Light Edition:** northern European landscape interpretation.
  Luminous open landscapes, gentle gouache-like paint and restrained seasonal
  daylight. May style anchor, 12 light title zones. Rect (0.34, 0.20, 0.32, 0.60).
- **Polar Lights Edition:** artistic interpretation of northern Arctic light
  throughout a year, not an aurora visibility, latitude, astronomical forecast
  or calendar of actual phenomena. January style anchor; May–July are pale
  long evening/midnight sun/glacier light, the other nine are dark dusk/aurora
  scenes. Light zones use the Nordic rectangle; dark zones use
  (0.34, 0.20, 0.32, 0.50), preserving dark sky above luminous landscape details.

Both are selected explicitly by the caller; neither describes every locale
or real seasonal conditions. The source images are separately generated,
not copies of external art. Original generated PNG masters remain separate from
the delivery JPEGs; the exact originating image hashes and prompts are recorded.

## Qualification

The v2 title area is replayed over every decoded delivery JPEG pixel: convert
the encoded sRGB RGB components to linear light, compute relative luminance
using coefficients 0.2126/0.7152/0.0722 and calculate
(max(Ltext,Lpixel)+0.05)/(min(Ltext,Lpixel)+0.05).
Lower pixel bounds are floored; upper bounds are ceiled. The minimum, not the
mean, is recorded to three decimals. The unrounded value must be at least
4.5:1. This is a conservative raster contrast witness; it does not certify
text rasterization, responsive layout, a platform implementation, final PDF
print output or accessibility conformance.

Each pack has an unlabelled gallery preview of the source compositions and a
separate title-preview JPEG (illustrative English heading placement; neither
preview is a selectable asset). No typeface is distributed as a font resource.
The displayed heading remains external to the 24 JPEG assets.

Execute from repository root:

```sh
python3 Tools/verify_artwork_catalog.py
python3 Tools/verify_artwork_catalog.py --pixel-proof
python3 Tools/verify_artwork_catalog_r1.py
python3 Tools/verify_artwork_catalog_r1.py --pixel-proof --schema
```

The R1 verifier includes the unchanged R0 verifier, checks all 36 asset
identities/source and delivery digests (24 v2, 12 v1), validates frozen v2
profile rules, normalized geometry, JPEG and ICC witnesses, and exact file
inventory. `--pixel-proof` requires Pillow; `--schema` requires jsonschema.
Catalog verification is offline, dependency-free without those flags, and
does not qualify a decoder for untrusted external assets.

Release gates remain: maintainer visual approval, rights and provenance
review, actual consumer layout/contrast/accessibility and any platform/print
qualification. An edition must remain explicitly opt-in; no automatic
SwiftPM resource addition, network access, locale selection, or runtime API
change is introduced.
