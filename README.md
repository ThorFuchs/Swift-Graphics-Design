# Swift-Graphics-Design

Shared, offline design resources for Swift graphics: colors, palettes, dimensions, typography, and the engine-independent semantic style vocabulary.

**GD-R0 — development baseline, not a released package.** DTCG 2025.10 is the canonical token interchange format; this project adds versioned resource selection, palette manifests and font resource identities. It is not a CSS engine, chart renderer or full DTCG implementation.

- 148 CSS named colors plus transparent; 15 original 11-step sRGB ramps.
- 10 palette candidates and five named dimension scales.
- 18 selected font-family candidates, with public upstream source locks, not installed or admitted fonts.
- A dependency-free Swift foundation and reproducible catalog checks.

See [architecture](Design/Architecture.md), [font source lock](Design/FontSources.lock.json), [qualification](Design/Qualification.md) and [resource selectors](Design/selectors.example.json).

## License

Apache-2.0 for original package code and design resources. Font programs are separately licensed; no font programs are distributed in R0. Named CSS colors are standard color-name/value data; provenance is recorded in [NOTICE](NOTICE).
