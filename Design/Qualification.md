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
The Python generator also emits a fresh reference receipt to stdout; the checked-in BootstrapReceipt records the migration checks only. Native macOS/iOS, Swift 6.4 and real resource packaging remain to be tested.
