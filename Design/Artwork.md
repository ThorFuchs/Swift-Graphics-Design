# ART-R0 — Seasonal Artwork resource catalog

Status: candidate; independent of GD-R2 paint and design-token resolution.

**Presentation update (2026-12-17):** [artwork-first policy](Artwork-Presentation.md)
supersedes former title-overlay defaults. Preserve all prior asset bytes
and title-safe receipts as optional capabilities, not title placeholders.
Scope: optional, static, engine-independent editorial artwork. No new renderer,
Swift API, calendar engine, calendar semantics, or automatically bundled asset is
introduced.

## Resource model

An **artwork edition** is an immutable, versioned set of related assets that
share a medium, subject direction, role, geometry and presentation contract.
The first profile is `seasonal.header`: a decorative panoramic header that can
be selected at month granularity. This is not a DTCG color, a paint preset, a
background brush, a place, or a calendar event. The calendar application may
place the image in any suitable decorative image slot; it remains optional.

Each edition has an explicit stable ID, semantic version, status and regional
seasonal profile. Its ordered asset inventory contains one asset per Gregorian
month, keyed numerically (1–12), not by localized labels or filenames. Stable
asset identity is independent of version, encoding and locale. Resolve an
**edition ID + exact edition version + month** to a manifest entry and its relative
file path. Never resolve a URL, a mutable branch, or a user-controlled file
path implicitly. Consumers should package a resolved local copy and verify
its byte count and SHA-256 before use. A future corrected release must use a
new edition version; never silently replace already distributed bytes.

The manifest shape is defined by [artwork-edition.schema.json](artwork-edition.schema.json).
Beyond shape validation, the verifier checks ordered complete month coverage,
identity, file inventory, dimensions, ICC, content hashes and byte bounds.
Version 1 admits a single delivery JPEG per month and records the originating
PNG hash separately; future rendition groups are a schema evolution, not a
silent change. Origin masters are intentionally not distributed in this pack.

## Selection and composition

- **Monthly:** select the month of the caller's explicit reference date.
- **Weekly / daily:** optionally reuse the same monthly artwork for the caller's
  explicit reference date; no separate weekly or daily artwork inventory.
- **Cross-month week:** caller supplies an explicit reference date (for example
  the first visible day). No locale-, date-, timezone- or hemisphere-derived
  fallback is implemented by this catalog.
- **Region:** the edition is a Northern Hemisphere, temperate Central Europe
  interpretation, not a global month-to-season rule and not a botanical
  phenology reference. Applications should let the user opt in and choose an
  edition; never guess climate from locale or reverse the mapping.
- **Missing/unsupported:** use the unchanged text-only heading; do not substitute
  the nearest month, an unrelated theme or background, or fetch network assets.

Images are opaque and include their warm paper background. Use the exact
3:1 canvas as the preferred presentation. Fit proportionally; do not stretch,
mirror, recolor, invert for dark mode or crop away the botanical edges to force
a narrow frame. For mismatched frames, fit within the available space,
separate header text from art when necessary, or show no art. An approved
alternative ratio would be an explicitly reviewed rendition in a future version.
Coordinates are in normalized image space, origin upper left, positive y down.
The conservative title-safe rect is x=0.34, y=0.20, w=0.32, h=0.60, with focal
point (0.5, 0.5). Keep text wholly in this rectangle after placing the image.
If localization, dynamic type or zoom exceeds it, move the semantic heading
outside the artwork. Use a dark text treatment; #282D25 is the proof ink, not
a mandatory app-wide token. Measure final rendered contrast; the light artwork
is not an automatically qualified dark-mode background.

No text, month name, numbers or logos are embedded. The application supplies
localized accessible heading text using its own typography and date formatting.
The artwork has no semantic calendar information, focus target or required
alternative text when used decoratively. In a gallery context, expose the
editorial description instead. Calendar information remains complete without art.

## Art direction: Botanical Watercolor Edition

Original AI-generated imagery, fine warm ivory cotton paper, traditional
transparent watercolor, delicate pigment blooms and organic detail, botanical
vignettes at far edges, quiet central title space. Seasonal botanical motifs,
restrained pigment colors, and continuity of texture and composition unite
the twelve distinct works. January is the reference artwork for the other
eleven. Avoid ornamental frames, photographic imagery, in-image lettering,
religious symbols and visual clutter. The monthly motifs are artistic, not
scientifically exact species plates.

## Distribution and qualification

The catalog is located in [Assets/](../Assets/README.md), outside
`Sources/GraphicsDesign/Resources`. Installing GraphicsDesign does not copy
this optional pack into the SwiftPM bundle. Apps may copy an entire pinned pack
or selected verified files into their own resource bundle; distribution, cache,
decoding, runtime path resolution, accessibility and platform admission remain
consumer responsibilities. The manifest is not a data download instruction.

Deliverables: 2172 × 724 opaque, 8-bit RGB JPEGs, with embedded sRGB ICC,
quality 92, 4:4:4, no resize. Untagged RGB generation masters are interpreted as
sRGB. Encoding the actual generated pixels for delivery is not regeneration;
the source PNGs remain separate. Prompts are provenance, not a reproducible
generator guarantee. The delivery JPEGs do not claim to retain source Content
Credentials. The repository's existing Apache-2.0 policy for original design
resources is the intended policy; maintainer provenance/rights and licensing
review is an explicit release gate.

Run from repository root:

```sh
python3 Tools/verify_artwork_catalog.py
# Optional pixel-level replay (Pillow needed):
python3 Tools/verify_artwork_catalog.py --pixel-proof
```

ART-R0 candidate requires exactly twelve separately generated, visually
reviewed, distinct monthly assets; one stable ID per month; fixed exact
dimensions/aspect ratio; readable title-safe center; matching byte hashes,
embedded sRGB profile and optional no-art fallback. The evidence receipt is
not platform/renderer/print qualification. Release requires explicit owner art
review, licensing/provenance approval, layout/contrast tests in target
applications and any required platform qualification.
