# ART-R0 — Seasonal Artwork Resource Authority

Status: bounded catalog and production contract, 2026-12-16. Independent of GD-R3 Paint and GD-R4 Stickers; additive on GD-R2 main. No runtime product or renderer is changed in this wave.

## Ontology

- **Artwork motif**: reusable decorative visual subject, stable semantic ID.
- **Collection**: a coherent visual direction independent of an engine or locale.
- **Edition**: collection ID plus positive integer revision, with explicit calendar projection and seasonal context. An edition is immutable after admission.
- **Asset**: exact collection, edition revision, civil month, framing profile, asset revision, byte identity. A new picture or byte encoding receives a new asset revision; changing the native placement does not change it.
- **Rendition**: a separate encoding or resolution of an original generation. Generation/source and rendition digests differ. No invisible fallback to another collection, month, scope, or revision.
- **Selector**: author request referring to an exact edition, profile and month. A temporal host derives Gregorian month from its explicit civil reference date; the shared design resource library does not read clocks, zones, or `Calendar.current`.

Seasonal scope R0: `temperate-central-europe`. Gregorian month numbers 1...12 recur independently of year. This is a curated visual association, not botanical phenology evidence, weather, a holiday schedule, or universal season assignment. No automatic hemisphere rotation, locale-based switching or more granular day/week catalog. For a week spanning two months, the consumer supplies an explicit civil reference date. Other region profiles may be added when authored and reviewed, not inferred.

## Framing and composition

`banner-3x1`: a nominal 2400×800 physical-pixel master target; native generated size accepted when exact 3:1 and at least 1800×600, with no artificial enlargement. Upper limit 3840×1280. Render only in a dedicated decorative frame (header, footer, cover strip or standalone image). No clipping or stretching by default. Display at 3:1 or aspect-fit; aspect-fill into a different ratio is an explicit host choice and not qualified by R0. Source focus point normalized in image coordinates from top-left. No text embedded; typography remains live and independent. Reserve geometry explicitly; disabling art does not alter civil-date mapping. Do not overlay important text on an unqualified image. Themes may choose an explicit asset but must not recolor it. Source artwork cannot replace quantitative marks, annotations, or date labels. Assets are decorative and hidden from assistive technology by default unless the author supplies purpose-relevant accessible text.

DTCG remains the separate dimension/color/typography authority. Artwork is an external resource, not a DTCG custom token type or reusable paint. Consumers resolve the asset identity before layout/embedding. Host responsibilities include frame, margins, clipping, fitting, image decoder bounds, contrast, and raster DPI. SVG can embed validated PNG data; PDF can contain raster images while all type/lines remain native. No remote URL fetch, executable markup, arbitrary decode/import surface or implicit IP/locale detection.

## Catalog and distribution

`R0/production-plan.json` lists eight collection directions with 12 intended slots each; this is a plan, not 96 actual files. `R0/edition.schema.json` defines a review-candidate edition with exactly twelve assets; the manifest binds paths, dimensions, bytes, SHA-256, source generation digests, prompts, visual metadata, rights-review state and explicit usage. `R0/selector.schema.json` defines portable exact selection; no app/runtime claims. `Tools/verify_artwork_contract_r0.py` checks identities, slot completeness, confinement, SHA-256, PNG structure and raster bounds, and validates manifests against schemas in CI. The R1 edition will be a separate review candidate, not an admitted runtime pack. File checks are not editorial approval.

Preferred optional future Swift target `GraphicsDesignArtwork` with curated immutable packs (or separate pack products). The existing `GraphicsDesign` library must not depend on them, and no engine gets all raster bytes by default. A future typed provider can support local file/data handles and a WASI caller-provided resource subset.

## Production

Original generated artwork, no third-party image references, logos, characters, lettering or watermarks. Every slot receives a distinct prompt. Produce original native-res masters; preserve source hashes and prompt text. Canonical encoding RGB PNG, explicitly tagged sRGB, no alpha, no animation, no unneeded metadata. Conversion to sRGB must be explicit; if generation is unprofiled, record assumption rather than claim measured color accuracy. Source originals may be retained out of the default runtime bundle; cataloged master sizes and byte counts must be measured, not inferred. No upsampling to nominal target. Smaller optional delivery renditions must bind separate byte identity and undergo visual comparison.

First collection: Botanical Watercolor, pale paper, restrained hand-painted botanicals; twelve temperate Central European motifs. Run qualification at full view and at calendar-header scale. Candidate admission requires visual coherence, no baked text or unwanted crops, unique IDs/files, integrity, appropriate rights/notice review and native integration qualification. Until then `review-candidate` and `rightsReview: pending` are mandatory. No assertion of copyright ownership or license for generated material beyond applicable terms and review.

## Gates

- ART-R0: ontology, profile, schemas, plan, executable validator. Zero artwork in this commit.
- ART-R1A: 12 individually generated Botanical Watercolor candidates; complete manifest; independent byte and visual review.
- ART-R1B/C: Impressionist Landscapes and Modern Abstraction.
- ART-R2: five remaining collections.
- ART-R3: optional provider and native frame/layout specimen qualification.
- ART-R4: composite artwork, sticker and annotation specimens.
