# Qualification plan

R0 validates catalog metadata and numeric reference fixtures; a bounded Swift API is being established. No runtime engine, full DTCG resolver, font distribution, gamut conversion or color-vision admission is implied.

| Gate | Scope |
|---|---|
| GD01 | Trusted resource read, typed lookup, exact aliases, palette counts, negative tests, deterministic generation |
| GD02 | Full bounded DTCG Format/Color/Resolver implementation and interoperability, explicit units and derivation |
| GD03 | Acquire exact public font and notice files; SHA256, SFNT and cmap/sequence checks; verify actual rights, variation axes, resource and app size |
| GD04 | Shared font closure, CoreText and browser measurement, VectorKit exact-byte output and glyph audit |
| GD05 | Cross-engine role bindings, wrapper lock order, Graphviz/PlantUML layout metrics, native engines |
| GD06 | Palette contrast/CVD/grayscale, semantic-role/locale/print fixtures; independent consumer and export checks |
| GD07 | Public API stability, source and license closure, packaging and cross-platform release |

Font source lock contains 18 families, 60 expected font files, 29210324 bytes (Core 9 files, 9719516 bytes). Counts are from recorded upstream metadata, not measured downloads in this repository. A font cannot move from candidate to admitted without actual verified bytes and a passing declared target profile.

Check generated color catalog logically (JSON number spellings and key order are not identity):
```sh
python3 Tools/design_resources_r0.py --check
swift test
```
The Python generator also emits a fresh reference receipt to stdout; the checked-in BootstrapReceipt records the migration checks only. Swift 6.4 is now the manifest floor; native macOS/iOS and WASI runtime behavior, Swift 6.4 build results and real resource packaging require fresh evidence.

## GD-R1 additions

`python3 Tools/verify_paint_catalog.py` checks exact migrated geometry bytes, stable inventory, bounded operands, gradient stops, role references, mesh point topology witnesses, seeded materialization and drawing-style records. It does not certify paint sampling, visual fidelity or accessibility. GD02 includes paint selectors and gradient resolution. GD05 includes actual native lowering, render lanes and a bounded rough-style adapter with deterministic output/geometry invariants. GD06 includes black/white and small-mark pattern distinction, legend correspondence and output fidelity. GD07 gates macOS 15/iOS 18 and Linux builds; WASI requires matching SDK compile **and** runtime resource lookup (including Bundle.module) to be admitted. SwiftUI MeshGradient is an optional adapter, not core. CI WASI workflow_dispatch compile is experimental only.

## GD-R2 update

The additive [typed Paint API](PaintAPI.md) implements bounded resource resolution, ramp sampling, seeded mesh materialization and strict-shape selector decoding. Statements above describing missing Swift preset accessors are historical GD-R1 scope. Full DTCG import, renderer lowering, Apple/WASI execution and visual admission remain open.

## GD-R3

See [Portable paint and atlas](PortablePaint-R3.md). Numeric field tests, generated SVG, bounded sampled preview, atlas replay and platform-specific lanes are separate from renderer/visual/font admission.
