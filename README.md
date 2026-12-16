# Swift-Graphics-Design

Shared, offline design resources for Swift graphics: colors, palettes, dimensions, typography, paint resources, and the engine-independent semantic style vocabulary.

**GD-R1 — development baseline, not a released package.** DTCG 2025.10 is the canonical token interchange format; this project adds versioned resource selection, palette manifests and font resource identities. It is not a CSS engine, chart renderer or full DTCG implementation.

- 148 CSS named colors plus transparent; 15 original 11-step sRGB ramps.
- 10 palette candidates and five named dimension scales.
- 18 selected font-family candidates, with public upstream source locks, not installed or admitted fonts.
- 58 original repeating Tile candidates, 12 gradient presets, four mesh candidates and three drawing-style presets (resource data, not qualified renderers).
- A dependency-free Swift foundation and reproducible catalog checks.

See [architecture](Design/Architecture.md), [font source lock](Design/FontSources.lock.json), [qualification](Design/Qualification.md) and [resource selectors](Design/selectors.example.json).

## First Swift API

```swift
import GraphicsDesign

let catalog = try DesignCatalog.bundled()
let color = try catalog.namedColor("steelblue")
let palette = try catalog.palette("categorical.editorial")
let size = try catalog.dimension("dimension.font.m")
let label = try catalog.typography("typography.label")
let family = try catalog.font(role: "editorial") // metadata candidate: Noto Serif
```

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
