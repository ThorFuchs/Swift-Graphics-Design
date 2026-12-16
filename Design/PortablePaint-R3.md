# GD-R3 — portable paint and generated reference atlas

Base GD-R2 at 4e52b951b8b17992ec659fe91050c7c2ed3ca207. No source-catalog
changes, new fonts, dependency upgrades, or engine changes. Implementation
candidate until named CI lanes pass. Keep ownership explicit:

| Slice | Target | Qualification |
|---|---|---|
| Tokens and geometry resources | GraphicsDesign | existing Linux foundation |
| Gradient fields, categorical tile fields, seeded mesh data, decorative cubic strokes | GraphicsDesign | pure Swift + Foundation; finite numeric witnesses |
| Generated paint-only SVG / bounded embedded PNG | GraphicsDesignSVG | portable; no SVG input parser or PDF/PNG renderer |
| Smooth native mesh | GraphicsDesignApple | conditional SwiftUI, macOS 15/iOS 18; construction is not pixel parity |
| Reference atlas and smoke executable | graphics-design-atlas | host CLI; WASI smoke separately |
| SVG interpretation, font shaping, PDF/PNG output | Swift-VectorKit | separate package |

## Finite field profile

GD-R3 defines normalized geometry-box fields in y-down space. Linear is the
dot projection in normalized coordinates, radial is circular in that space
(elliptical after box mapping), angular zero is right and clockwise, center
chooses start, seam uses the closed spectrum. Outside linear/radial ramp
pads. Existing premultiplied encoded-sRGB sample arithmetic retained. Tile
inverse rotation then scale and phase maps to a half-open cell. Wrapped
primitive containment is closed and even-odd for polygons, later operations
win. Explicit finite bounds; no exact floating-point topology or edge
reconstruction theorem. Antialiasing and print minification are distinct.

Mesh triangulatedPreview is deliberately NOT SwiftUI's implicit Bezier
mesh. Straight row-major cells split NW-SE, barycentric premultiplied
encoded sRGB, background outside. No claim that smoothsColors is honored.
Native smooth SwiftUI adapter consumes actual positions/colors. No silent
substitution: SVG vectorOnly rejects meshes and angular gradients;
sampledPaint permits bounded PNG for angular, and requires separate mesh
approximation opt-in. The raster is paint only and reports fidelity.
PreviewPNG is bounded 8...256 RGBA pixels per axis, stored DEFLATE, not a
general image codec. SVG writer takes already resolved paint, not a full
request; caller owns drawing style, application opacity and fallback
authorization. Generated local definitions and unique caller ID namespace.
Tile geometry is lowered with wrapped ordered primitives and opaque ground,
preserving vector shapes. No arbitrary SVG rewriting, raw markup or external
references. Native SVG compatibility, seam rasterization, opacity/color
precision and actual consumer rendering require differential tests.

SketchGeometry uses xorshift32 from the explicit style seed, a bounded
perpendicular cubic control-point offset and exact start/end vertices.
No transform of data marks, no arrowhead/hit-test/clip semantics; consumer
must authorize decorative roles and include ink bounds. Hachure fill is
not implemented by the stroke kernel. This is not Rough.js equivalence.

## Atlas

swift run graphics-design-atlas <new-output-directory>

Nine generated SVG pages with all named colors, ramp stops, palettes,
dimension scales, 18 font identity candidates (NOT font rendering), 58
exact tile programs, 12 gradient presets, 4 explicit triangulated mesh
previews and 3 stroke-style previews. System labels are illustrative.
No font distribution or visual/accessibility admission. CI generates twice
and checks byte replay, XML structure, identities, embedded PNG checksums
and decoding. This is the first executable reference atlas, not yet
a visually accepted Gold Standard. Independent renderer comparisons and
font coverage remain GD03/GD04/GD05/GD06. Existing R0/R1 resources stay exact.

## VectorKit decision

Reviewed Swift-VectorKit main 2e8ed96dfc4108f064a10267b8c471ad73cd113c:
Package.swift, VectorRenderer.swift, VectorFontSet.swift, SVGFlattener.swift,
Rust/Cargo.toml, CI run 49765879585. Rust usvg/resvg/krilla bridge already
has Ubuntu test lane; public Swift product uses Apple XCFramework,
CoreGraphics, CoreText and CryptoKit, so no complete Linux Swift admission.
Recommend retaining VectorKit name/product, since it is an export pipeline,
and SwiftSVG is already used by other libraries (mchoe/SwiftSVG). No rename
or dependency changes performed. Separate future VectorKit portability
wave: exact font bytes provider, portable data/size types and digest,
Linux static C bridge with isolated exported symbols, explicit consumer
build, then WASM Rust/Swift bridge feasibility. SVG authoring/lowering can
remain portable and independent of PDF/PNG interpretation. Apple-specific
font discovery and WebKit flattening stay adapters. Avoid introducing a
second general renderer.

## Admission

Linux native tests and generated atlas replay; Apple CI builds/tests current
SDK, deployment floor settings do not prove execution on oldest OS.
WASI explicit matching SDK build plus --smoke execution and resource lookup;
never promote from compile-only. The existing pinned 6.4.3 SDK is retained.
No platform-specific or visual claim until actual results. No release tag.

## R3C qualification corrections

The first R3B native run passed all 15 Swift tests and generated two 454-entry
atlases. Its verifier could not start because the Swift image lacks Python.
The WASI build isolated the unavailability of atomic Foundation file writes.
R3C compiles out host-only export on WASI, retaining the actual bundled-data
smoke path; the host retains atomic output. Atlas verification runs in a separate
Ubuntu job on downloaded artifacts. Independent librsvg finite interior-pixel
witnesses compare 58 tiles and two analytic fields to Swift samples, plus actual
rendering of every atlas page. This is a finite independent renderer check, not
VectorKit parity, font or accessibility admission. Tiny SVG cells under 0.5 px
are explicitly rejected; entirely disjoint wrapped primitives are omitted.

## R3D WASI resource carrier

R3C cross-compiled and linked the full portable executable with the pinned
Swift SDK. WasmKit then trapped in Foundation Bundle.main during Bundle.module
resolution. No kernel failure was identified. The runtime catalog now reads
through one internal CatalogResources boundary. Host builds keep Bundle.module;
WASI compiles only the generated base64 carrier of seven exact canonical JSON
files (326440 raw bytes). The Python check proves that carrier is generated from the
source files byte-for-byte; no separate authored catalog or runtime file/network
access. Host compilation excludes the WASI carrier. The source bundle still
exists as build metadata; WASI does not access it. The bounded smoke now also
samples a mesh and emits embedded PNG bytes, while native atlas file export
remains host-only. Resource encoding overhead and actual WASM artifact size
must be measured before a distribution size budget is admitted.

R3E packages both native replay trees into one tar before artifact upload; the
host extracts and compares the two complete trees. R3C's multi-root upload
was not a valid replay receipt (verifier could not locate atlas-a/receipt.json).
