# GD-R2 — bounded typed Paint resource closure

Status: implementation candidate. GD-R1 data bytes remain unchanged. The new
PaintCatalog is additive; DesignCatalog tokenCount remains 414. This is a
trusted bundled-catalog reader, not a general DTCG/JSON/graphics importer.
No SwiftUI, CoreGraphics, JS or renderer dependency is added.

## API boundary

- PaintCatalog.bundled() resolves the complete frozen Tile/gradient/mesh/style
  bank or fails. Typed immutable outputs are separate from request operands.
- TilePreset retains stable ID/key, selected label, family, historical metric
  preview size, and ordered rectangle/circle/even-odd polygon geometry.
  Four channel colors are resolved in TileChannel order. TileBinding supplies
  explicit cellPx, anchorPx, phaseCycles and clockwise rotation in y-down space.
  Require finite bounded geometry and opaque channels; normalize phase and
  rotation into half-open intervals. Only exact ID/key lookup; JSON requires ID.
  Keep application opacity outside the opaque tile. No implicit default cell
  size conversion, affine skew, pattern renderer or accessibility admission.
- GradientPreset combines immutable concrete DTCG stops and normalized
  geometry-box linear/radial/angular geometry. The sample(at:) function is a
  one-dimensional encoded-sRGB premultiplied ramp evaluator, not a spatial
  gradient renderer. Input must be finite in [0,1]; repeated stops are
  right-continuous at the stop (last authored stop wins). Exact stop values
  retain source RGB even at zero alpha; interpolated zero-alpha values use
  zero RGB. No wide-gamut, arbitrary token aliases, repeat/reflect or general
  DTCG stop clamping admitted.
- MeshGrid resolves references and retains 3x3 positions, colors, background
  and interpolation-profile HOLD. Fixed perimeter and convex consistently
  oriented cells. seededMesh uses xorshift32-v1, nonzero UInt32 seed,
  1...64 explicit palette refs and jitter in [0,0.2]. Two center draws,
  rounded to nine decimal places (nearest/even), followed by nine palette draws.
  Validate all palette entries; replay the bundled seeded-studio by exact values.
  No portable smooth-patch implementation or backend equivalence claimed.
- DrawingStyleID resolves precise or immutable sketch parameters. No geometry
  perturbation is performed here. Fallback permission remains explicit; it is
  not a renderer capability. Preserve opacity and style as independent values.
- resolve(selectorJSON:) accepts a bounded single object matching the GD-R1
  selector shapes, max 16 KiB, exact fields and typed values, then resolves
  all references. Foundation JSONDecoder is not a certified hostile-input or
  duplicate-key rejecting parser. Full DTCG resolver and general import remain
  separate GD02 scope. Codable output/wire round trip is not promised.

## Qualification

The new tests traverse all 58 tiles, 12 gradients, 4 meshes, 3 styles;
check alias identity, typed primitives, modulo phase/rotation, invalid
geometry/opacity/color refs, premultiplied ramp arithmetic and repeated
stops, seeded recipe replay, selector shape/size rejection and fallback policy.
R0 tests and GD-R1 metadata checks stay intact. CI evidence is the pinned
commit's actual run; no Apple deployment-floor/WASI runtime/renderer admission
is inferred. Next: malformed bundled-resource controls, actual WASI bundle
lookup and Apple lanes; then renderer capability contracts and qualified
native/vector lowering. Do not equate exact resource data with visual fidelity.

## GD-R3

See [Portable paint and atlas](PortablePaint-R3.md). Numeric field tests, generated SVG, bounded sampled preview, atlas replay and platform-specific lanes are separate from renderer/visual/font admission.
