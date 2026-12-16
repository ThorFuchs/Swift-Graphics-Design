# GD05 — shared Paint and DrawingStyle integration

Central resource authority: existing GD-R2 PaintCatalog (58 original Rhoe Tile
programs, 12 gradient presets, 4 mesh candidates, 3 drawing styles) and the
GD-R3 portable candidate. DTCG 2025.10 remains the interchange format for
standard types. Paint geometry, repetition/anchor/phase, mesh topology and
drawing style are companion typed values. Do not copy the catalog to consumers.
Pin a qualified shared revision and preserve precise as the default.

## Drawing-style implementation

Expose shared precise, sketch-light, sketch-notebook selections plus explicit
positive seed and fidelity/capability. Existing native SketchGeometry is
stroke-only (fixed vertices, reproducible bounded cubic controls); it is not
Rough.js and does not implement notebook hachure yet. Keep native Linux/WASI
and non-JS engines independent of JSCore/WebKit. The optional trusted Rough.js
provider is a separate wrapper/host integration: pin exact upstream source,
bundled bytes, lockfile, MIT notice and transitive licenses, verify available
generator API and operation budgets, convert typed numeric operands and
returned finite paths only. No user-authored JS, URLs or dynamic import,
no global substitution or blob duplication merely for a backend that already
bundles the feature. Preserve typography, nominal coordinates, anchors,
legend identity and layout; account for ink envelope and clip. Do not
promise identical seed geometry across backends. Hachure is not an exact Tile.

Preferred first actual routes: Mermaid bundled look/seed; PlantUML bundled
handwritten option (prove determinism); AntV G2 compatible Rough SVG plugin
in JSCore (prove host support). Evaluate shared restricted generator/semantic
adapter for Plot, Vega and ECharts only where supported. Graphviz, Temporal,
Cartography, Color and Composition prefer the portable native stroke kernel.
Keep precise original artwork and cached identity unchanged; include style,
seed, resource snapshot, resolved backend revision and fallback in styled
cache/provenance. Advertise per-profile, per-role, per-output capability with
typed unsupported diagnostic; explicit opt-in for bounded raster paint only.
Source references: https://roughjs.com/ ; https://github.com/rough-stuff/rough/wiki ;
https://mermaid.js.org/config/schema-docs/config-properties-look.html ;
https://g2.antv.antgroup.com/en/manual/extra-topics/plugin/rough ;
https://plantuml.com/en/handwritten .

## Distributed work register

Tracking parent: [GD05 #7](https://github.com/ThorFuchs/Swift-Graphics-Design/issues/7).
All of the following are implementation assignments, not evidence that these engines
currently support the feature. No automatic dependency pin, merge or release.

| Repository | Work item |
|---|---|
| Swift-Mermaid | [#9](https://github.com/ThorFuchs/Swift-Mermaid/issues/9) — host-controlled Mermaid handDrawn style and Paint roles |
| Swift-PlantUML | [#6](https://github.com/ThorFuchs/Swift-PlantUML/issues/6) — deterministic PlantUML handwritten rendering and Paint bindings |
| Swift-AntV | [#6](https://github.com/ThorFuchs/Swift-AntV/issues/6) — optional AntV G2 Rough SVG plugin and shared Paint mapping |
| Swift-Vega-Lite | [#7](https://github.com/ThorFuchs/Swift-Vega-Lite/issues/7) — semantic Vega scenegraph sketch and gradient/pattern lowering |
| Swift-ECharts | [#7](https://github.com/ThorFuchs/Swift-ECharts/issues/7) — ECharts Paint, accessibility decals and controlled sketch route |
| Swift-GraphViz | [#8](https://github.com/ThorFuchs/Swift-GraphViz/issues/8) — preserve Graphviz layout with optional native sketch and Paint |
| Swift-Plot | [#14](https://github.com/ThorFuchs/Swift-Plot/issues/14) — plan Observable Plot Paint and Rough.js host adapter |
| Swift-Temporal-Graphics | [#18](https://github.com/ThorFuchs/Swift-Temporal-Graphics/issues/18) — shared Paint and native SketchGeometry for calendar roles |
| Swift-Cartography | [#1](https://github.com/ThorFuchs/Swift-Cartography/issues/1) — shared cartographic Paint, accessibility patterns and decorative sketch |
| Swift-Color-Graphics | [#1](https://github.com/ThorFuchs/Swift-Color-Graphics/issues/1) — shared Paint for swatches, gradient specimens and decorative sketch |
| Swift-Composition-Graphics | [#2](https://github.com/ThorFuchs/Swift-Composition-Graphics/issues/2) — resolve shared Paint and native decorative sketch roles |
| Swift-Diagrams | [#8](https://github.com/ThorFuchs/Swift-Diagrams/issues/8) — unified drawingStyle and Paint request routing across engines |
| Swift-Diagram-Gallery | [#4](https://github.com/ThorFuchs/Swift-Diagram-Gallery/issues/4) — verified paint and sketch specimens in cross-engine Gallery |
| Swift-VectorKit | [#12](https://github.com/ThorFuchs/Swift-VectorKit/issues/12) — qualify generated Paint SVG and sketch paths in export pipeline |

## Qualify in sequence

1. Close central geometry/renderer candidate gate and review actual Paint API.
2. Native and already-bundled routes first, proof before adoption.
3. Optional pinned Rough.js provider and semantic target authorization for
   remaining compatible hosts. Unsupported profiles stay explicit.
4. Swift-Diagrams request routing and Gallery specimen matrix, then
   independent VectorKit PDF/PNG/vector preservation and accessibility review.
5. Native 6.4 Linux/macOS, iOS floor builds, WASI only where actual execution
   has been qualified; app gallery floors remain independent.
