# Swift-Graphics-Design

Shared, offline design resources for Swift graphics: colors, palettes, dimensions, typography, paint resources, and the engine-independent semantic style vocabulary.

**GD-R3 — development baseline, not a released package.** DTCG 2025.10 is the canonical token interchange format; this project adds versioned resource selection, palette manifests and font resource identities. It is not a CSS engine, chart renderer or full DTCG implementation.

- 148 CSS named colors plus transparent; 15 original 11-step sRGB ramps.
- 10 palette candidates and five named dimension scales.
- 18 selected font-family candidates, with public upstream source locks, not installed or admitted fonts.
- 58 original repeating Tile candidates, 12 gradient presets, four mesh candidates and three drawing-style presets (resource data, not qualified renderers).
- A dependency-free Swift foundation and reproducible catalog checks.
- ART-R0/R1/R2/R3/R4/R5/R6/R7/R8/R9/R10: a separately distributed, opt-in [artwork catalog](Assets/README.md), with 192 seasonal headers in sixteen candidate editions.

See [architecture](Design/Architecture.md), [font source lock](Design/FontSources.lock.json), [qualification](Design/Qualification.md) and [resource selectors](Design/selectors.example.json).

## Optional artwork (ART-R0 / ART-R1 / ART-R2 / ART-R3 / ART-R4 / ART-R5 / ART-R6 / ART-R7 / ART-R8 / ART-R9 / ART-R10)

[Artwork catalog](Assets/README.md) · [ART-R0 resource contract](Design/Artwork.md) · [ART-R1 presentation contract](Design/Artwork-R1.md) · [ART-R2 editions](Design/Artwork-R2.md) · [ART-R3 editions](Design/Artwork-R3.md) · [ART-R4 editions](Design/Artwork-R4.md) · [ART-R5 fixed-scene seasonal cycles](Design/Artwork-R5.md) · [ART-R6 Fujisan](Design/Artwork-R6.md) · [ART-R7 seasonal produce still lifes](Design/Artwork-R7.md) · [ART-R8 wildlife vignettes](Design/Artwork-R8.md) · [ART-R9 zodiac starlight](Design/Artwork-R9.md) · [ART-R10 celestial figures](Design/Artwork-R10.md).
The candidate art pack is intentionally outside the default SwiftPM resource bundle; existing token and paint APIs are unchanged. Verify all sixteen candidate packs with `python3 Tools/verify_artwork_catalog_r10.py`.

## Artwork-first presentation

[ART presentation policy](Design/Artwork-Presentation.md) makes functional calendar headings external by default; artwork negative space is compositional, not a title placeholder.

[SOLAR-R1: Twenty-Four Seasons](Design/Artwork-Solar-Terms-R1.md) adds a separate 24 solar-term artwork catalog and 12 deterministic Gregorian-month renditions, preserving the existing 192 monthly pictures.

[Regional January studies](Design/Artwork-Solar-Regional-Studies-R0.md): six unified whole-picture designs across Yellow River, Jiangnan and Lingnan, in two painterly approaches.

## Calendar art discovery

[LUNAR-R0: Lunar Seasons](Design/Artwork-Lunar-Seasons-R0.md) is a separate, exploratory annual-animal/seasonal-paper art family. Three style specimens only; existing Gregorian-month editions remain unchanged.

## Swift API

```swift
import GraphicsDesign

let catalog = try DesignCatalog.bundled()
let color = try catalog.namedColor("steelblue")
let palette = try catalog.palette("categorical.editorial")
let size = try catalog.dimension("dimension.font.m")
let label = try catalog.typography("typography.label")
let family = try catalog.font(role: "editorial") // metadata candidate: Noto Serif
```

The additive paint API resolves the entire candidate bank without a renderer:

```swift
let paints = try PaintCatalog.bundled()
let gradient = try paints.gradient("aurora")
let midpoint = try gradient.sample(at: 0.5)
let tile = try paints.resolve(tile: TileBinding(
    preset: "TIL-0007",
    channels: ["color.semantic.paper", "color.semantic.ink",
               "color.semantic.ink", "color.semantic.ink"],
    cellPx: PaintSize(width: 12, height: 12)
))
let mesh = try paints.mesh("seeded-studio")
let style = try paints.drawingStyle(.sketchLight)
```

See [typed Paint API](Design/PaintAPI.md) for precise scope and validation.
The foundation is a trusted bundled-catalog reader with type-checked aliases,
sRGB values, px dimensions, typography composites and palette lookup. It does
not install fonts, accept arbitrary untrusted DTCG documents, or implement the
full Resolver Module. Swift 6.4 is the package minimum; deployment floors are macOS 15 and iOS/iPadOS 18. Linux is a primary target. WASI is an explicit portability qualification lane, not yet admitted. See [Paint and drawing styles](Design/Paint.md).

```sh
python3 Tools/design_resources_r0.py --check
python3 Tools/verify_paint_catalog.py
swift test
```

To qualify original font files, prepare a separate source directory using the
explicit public URLs or hash-pinned archive members in the source lock, then
run `python3 Tools/verify_font_sources.py /path/to/sources --tier core`.
Source-byte verification does not imply font parsing, rights, coverage or
engine admission; nothing is copied into the package automatically.

## License

Apache-2.0 for original package code and design resources. Font programs are separately licensed; no font programs are distributed in R0. Named CSS colors are standard color-name/value data; provenance is recorded in [NOTICE](NOTICE).

## Portable paint and reference atlas

See [GD-R3](Design/PortablePaint-R3.md). Optional products GraphicsDesignSVG
and GraphicsDesignApple keep generated SVG and SwiftUI adapters separate.
Run `swift run graphics-design-atlas <new-output-directory>` to generate
the nine candidate atlas pages. Font candidates are metadata only; sampled
mesh previews are not smooth SwiftUI renders. No release admission implied.

## Planned artwork production

[SOLAR-R3 — Regional Landscape Annual Production Sprint](Production/SOLAR-R3/README.md)
specifies the 72-image Chinese solar-term regional annual collection.
Six January studies serve as immutable references; the remaining 66
paintings are a commissioned work order, not a released asset catalog.

[FEST-R0 — Festival Banner Production Sprint](Production/FEST-R0/README.md)
commissions 15 reusable festival motifs in Xiěyì and Gōngbǐ. The 30
planned festival banners complement the regional seasonal editions.
