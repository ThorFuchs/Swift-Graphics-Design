# SOLAR-R3 — Regional Landscape Annual Production Sprint

**Commission:** 2026-12-17 · planned, not generated in this sprint brief.
Complete six independent Gregorian annual art editions, 3 regions × 2
Chinese painting-inspired approaches × 12 months. **72 deliverables,
66 newly generated whole paintings; six January paintings reused byte-for-byte.**
The owner approved the six January studies as the visual starting point.
This is asset production, not a calendar implementation or a UI task.

## The six approved visual anchors

![January comparison, region × style](../../Assets/CalendarArt/solar-terms/regional-landscape-studies/v0/preview-comparison.jpg)

| Region | Xiěyì 寫意 | Gōngbǐ 工筆 |
|---|---|---|
| Yellow River · Sanmenxia, Henan | [January](../../Assets/CalendarArt/solar-terms/regional-landscape-studies/v0/images/yellow-river-xieyi.jpg) | [January](../../Assets/CalendarArt/solar-terms/regional-landscape-studies/v0/images/yellow-river-gongbi.jpg) |
| Jiangnan · Hangzhou West Lake, Zhejiang | [January](../../Assets/CalendarArt/solar-terms/regional-landscape-studies/v0/images/jiangnan-xieyi.jpg) | [January](../../Assets/CalendarArt/solar-terms/regional-landscape-studies/v0/images/jiangnan-gongbi.jpg) |
| Lingnan · Xinghu / Seven Star Crags, Guangdong | [January](../../Assets/CalendarArt/solar-terms/regional-landscape-studies/v0/images/lingnan-xieyi.jpg) | [January](../../Assets/CalendarArt/solar-terms/regional-landscape-studies/v0/images/lingnan-gongbi.jpg) |

- [R2 design research](../../Design/Artwork-Solar-Regional-Studies-R0.md)
- [Exact original prompts](../../Assets/CalendarArt/solar-terms/regional-landscape-studies/v0/prompts.md)
- [R2 catalog with SHA-256](../../Assets/CalendarArt/solar-terms/regional-landscape-studies/v0/catalog.json)
- [Artwork-first policy](../../Design/Artwork-Presentation.md)
- [Month × region motif matrix](seasonal-motifs.tsv) (33 new scenes; January from R2).
- [Source and uncertainty register](SOURCES.md)
- [Executable job plan](jobs.json) (72 entries, 66 generation jobs, exact prompts and references).
- [Codex kickoff prompt](CODEX.md)

## Art direction — one place, twelve moods

Think of the Twelve Faces of Fuji principle, adapted respectfully to three
Chinese places. Imagine revisiting the same shore over a year. January's
viewpoint, perceived distance, relative land/water/sky proportions,
distinctive landforms and horizon are the continuity anchor. Do not copy
January's winter vegetation or weather. The year should read as a coherent
sequence when all twelve images are viewed together, while every painting is
an original standalone artwork.

- **Yellow River:** low wide eye-level wetland at Sanmenxia, broad river and
  subdued low loess hills behind it. Keep the sandy low shore/hill silhouette,
  no gorge or tall mountain. Cold winters, spring wind/rain, summer green
  reeds, golden autumn and wintering swans. Winter water remains mostly open.
- **Jiangnan:** West Lake, Gushan silhouette, Bai Causeway's delicate
  horizontal line, tiny distant subtle arched bridge in the right half.
  Preserve these even in rain or haze; never replace by a village or huge
  pagoda. Willow and peach spring, lotus summer, osmanthus autumn, plum winter.
  Damp and airy, no compulsory snow.
- **Lingnan:** Xinghu Star Lake with the low rounded forested limestone
  crags of Zhaoqing, overlapping rocky contours and calm reflections.
  Preserve this specific karst rhythm. Subtropical evergreen ground, long
  flowering season, summer moisture; selected deciduous bald cypress can
  turn copper in colder months. No snow, ice, tropical fantasy or Fuji.

Gentle, quiet, natural, elegant. Let the fine ivory-fiber paper have a
physical presence: restrained pigment, variable translucent ink density,
soft light, elegant silhouettes, nuanced muted palettes, no plastic textures,
photorealism, flat iconography, heavy black outlines or saturated spectacle.

**Composition invariant:** 3:1 canvas, panoramic from edge to edge, first
term's foreground vignette predominantly outer left (~0–30%), second
predominantly outer right (~70–100%), central ~30–70% still a painted
landscape, airy and low-density. Let stems and reflections merge naturally
into the landscape. Never insert an empty solid rectangle, hard divisions,
swatches, collage boundaries or separate panels. One or two focal objects
per side plus sparse subsidiary details; prioritize authentic silhouettes
and plausible scale. No text, numbers, signature, artist seal, lanterns,
festival props or annual zodiac. The quiet center is **not** a title slot.
No mandated center contrast test or later title overlay. Semantic headings
live outside the art. Any future artistic calligraphy is a separate commission.

The calendar's term pair is read from existing SOLAR-R1 Gregorian month
catalog. Left = first solar term starting in that Gregorian month in
Chinese reference civil time; right = second. These are poetic temporal
associations, not fixed weather forecasts or canonical symbols. Match local
phenology instead of making every profile snowy at 大雪. Same month pair
across all six; distinct region and technique, not six different calendars.
No lunar-year/animal overlay; no runtime resolver changes.

## Two painting approaches, same narrative

**Xiěyì-inspired:** expressive economy of ink and color, variable brush
pressure, diffused watery pigment, wet-to-dry textures, atmospheric depth,
suggested details and graceful negative space. Allow edges to dissolve;
avoid uncontrolled splattering, blurred or illegible main motifs. Less
descriptive but recognizable. Use matching regional Xiěyì January full image
as an actual visual reference, plus previous accepted same-series month
when useful for continuity. The January anchor remains primary.

**Gōngbǐ-inspired:** very fine precise contour, sensitive line weight,
botanically plausible structure, layering of tranquil pigment and careful
veining/feathering, not overfilled or mechanical. Maintain the same
relative landscape geometry, same month motifs and broad palette narrative
as the Xiěyì partner, but a visibly different brush approach. Reference
the region's Gōngbǐ January and the accepted same-month Xiěyì full image.
Repaint the entire scene with ImageGen; never apply a filter to the partner.
Both styles remain gentle and both are contemporary interpretations, not
claims of an authentic classical painting or practitioner-made calligraphy.

## Production order and failure handling

1. Read repository agent instructions and relevant ImageGen skill. Verify
   access to the actual ImageGen tool and reference-image capability; if
   absent, stop with a precise BLOCKED report, do not fake assets or fall
   back to SVG, other models, hand drawing or network generation.
2. Run `python3 -B Tools/verify_solar_regional_studies.py`, then
   `python3 -B Tools/build_solar_regional_production_plan.py --check`.
   Inspect all six individual anchors at actual size, not only contact sheet.
   Do not modify anchors or earlier catalogs. Record starting commit.
3. Pilot February across all regions × styles; generate the three
   Xiěyì works first, review, then three Gōngbǐ with paired reference.
   Produce a six-image comparison, check fidelity and distinguishability.
   If quality is poor, retry actual whole ImageGen paintings with explicit
   correction notes before advancing. Record rejected attempts outside
   delivery catalog. Do not publish a poor candidate just to hit count.
4. Proceed March–December, same monthly order. One actual ImageGen
   generation request per artwork/attempt; no contact-sheet generation,
   tile splitting, compositing side halves, pasted elements, automated
   season recolors or crop reuse. Optional bounded batching of independent
   jobs if supported; Gōngbǐ depends on the accepted Xiěyì partner. Track jobs
   durably as pending/generated/accepted/rejected/blocked. Checkpoint each
   month, visually review the three pairs and adjacent-month continuity.
   If quota/tool unavailable, stop cleanly at checkpoint with exact
   finished/remaining jobs; resume from hashes, not from scratch.
5. Assemble six full-year sequences; January is a bit-exact copy of each
   reference into the final edition path (same git blob), not regenerated.
   Revisit any drift, anomalous season, duplicated artwork or inconsistent
   composition before candidate closure. Do not claim cultural approval.
6. Commit only sprint changes on a dedicated branch off this briefing
   branch, preserve existing data; open draft PR to the briefing branch.
   Do not merge prior PRs or touch Swift APIs/default bundles. Human review
   is the promotion gate, not required to generate remaining candidate art.

## Delivery contract

New root `Assets/CalendarArt/solar-terms/regional-landscapes/v1/`:

- `<region>/<style>/01.jpg` … `12.jpg`; exactly 72 standalone JPEGs.
- Native intended 3:1 source, delivery **2172 × 724 px**, RGB embedded sRGB,
  JPEG q92, 4:4:4. Deterministic aspect-preserving normalization only;
  reject composition-damaging crop or stretch. Record exact dimensions,
  crop coordinates (if any), conversion settings, ICC, source/delivery
  byte SHA-256. Keep unmodified source PNGs and attempt receipts in a
  designated source custody location outside runtime repository; if a
  persistent original location cannot be verified, report that limitation.
  No source duplication into SwiftPM. No use of post-processing to paint.
- `catalog.json`: schema/version/explicit candidate status; six stable
  edition IDs, 12 records each, region, style, Gregorian month, left/right
  existing solar-term IDs, record ID, reference paths and SHA-256,
  path, bytes, dimensions, delivery and native-source SHA-256, source
  provenance, accepted attempt ID; text-free, external heading and no
  annual animal. No inherited v2 title-safe fields. Use plan IDs and paths.
- `prompts.jsonl`: exact submitted prompt for each new attempt including
  reference paths/digests and tool provenance, outcome. January rows
  reference R2 historical prompt and source hash, not fictional new calls.
- `qualification.json`: structural checks, per-asset visual checklist,
  all 72 source and output hashes verified as applicable, all six January
  delivery hashes verified, source custody, scope / preserved earlier
  catalogs, remaining human gates.
- `previews/`: six labeled 12-month contact sheets, twelve labeled
  monthly 3×2 comparison sheets; labels outside artwork, no missing rows.
  These may be composed mechanically for comparison, never delivery art.
- README with six editions, selection contract and review state;
  add a new independent verifier for this catalog, run it alongside
  prior R2/R1/R10 checks. Update root and Assets indexes only after the
  actual candidate inventory exists. No false 72-ready claim during build.

## Acceptance and review

Mechanical: exactly 72 paths/IDs, six editions × 12 distinct months,
66 actual new full ImageGen masters + exact six January masters, unique
source and delivery hashes (January may repeat only across old vs new
catalog), correct term ordering, file size/hash/format/dimensions/profile,
reference digest checks, no missing files, no stale metadata, no
untracked delivery files. January equality is byte-level, not perceptual.
Check old catalogs unchanged against baseline (16 × 12 historical headers,
24 term artworks, 12 previously derived headers, 6 January studies,
LUNAR-R0). New art is an opt-in independent catalog.

Visual review: for every image inspect entire canvas and each foreground
at 100%, then at intended header scale. Record pass/fail plus concrete
observation for each: recognizable regional anchor and viewpoint; left
and right correct and plausibly seasonal; natural species anatomy and
scale; quiet but painted center; unified edges/lighting; no synthetic
text/seals, framing, distortions or triggering animals; intentional
brushwork; pleasant paper and palette; no crop damage. Compare all
same-month pairs (style distinct but scene equivalent), all adjacent
months including Dec–Jan transition (continuity but meaningful evolution),
and all three regions (climates distinctly expressed). Use subjective
review honestly; hashes cannot prove composition or cultural authenticity.
If a motif cannot be rendered convincingly or source is uncertain,
prefer a verified nearby seasonal motif with a documented decision; no
silent substitutions. No per-asset release if visually failed.

Final output report: branch / commit / draft PR, exact count by edition,
generated/reused/rejected/blocked, comparison sheets and verifier output,
source custody, open decisions. Candidate is not release: owner final
visual review, Chinese-native cultural/editorial review, rights and
consumer qualification remain outstanding. No claims of geographic
survey accuracy, authentic commissioned Chinese art or universal local
custom.
