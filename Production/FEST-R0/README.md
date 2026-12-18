# FEST-R0 — Festival Banner Production Sprint

Commissioned 2026-12-18. Produce **15 reusable festival motifs in two
painting approaches, 30 standalone panoramic banners**. Each motif has
one setting and a pair of canvases. Calendar date and presentation
select an existing painting. The project already specifies six regional
seasonal editions in [SOLAR-R3](../SOLAR-R3/README.md). Those editions
provide the monthly reserves when eligible festival art is absent.

## Production inputs

- [Motif briefs](motifs.tsv) define two foreground elements, setting,
  palette and editorial limits for every pair.
- [Festival catalog](festivals.json) defines stable IDs, German and
  Chinese labels, recurrence, catalog groups and cultural context.
- [Calendar fixture](occurrences-2027-2076.tsv) covers 750 festival
  occurrences in 600 month slots. [Sources](SOURCES.md) give the date
  basis and documentation of customs.
- [Work order](jobs.json) defines 30 individual ImageGen prompts, output
  IDs, reference SHA-256 values and pair dependencies.
- [Codex kickoff](CODEX.md) gives the production session's entry point.

## Complete motif inventory

| ID | Theme | Distinguishing subject | Set |
|---|---|---|---|
| laba | Lābā 臘八 | A bowl of warm grain porridge in cool winter air | Nine |
| chuxi | Chúxī 除夕 | Warm interior and the evening meal | Ring addition |
| newyear | Frühlingsfest 春節 | Vermilion paper cut and first morning light | Ring addition |
| lantern | Laternenfest 元宵節 | Paper lanterns and their reflections at blue hour | Nine |
| longtaitou | Lóngtáitóu 龍抬頭 | First field furrows and shoots | Nine |
| qingming | Qīngmíng 清明 | Rain, willow and remembrance | Nine |
| buddha | Buddha-Fest 佛誕 | Water and light in a Chinese Buddhist courtyard | Context addition |
| duanwu | Duānwǔ 端午 | Wrapped zòngzi with a low boat silhouette | Nine |
| tiankuang | Tiānkuàng 天貺節 | Airing a plain book and linen in sunlight | Context addition |
| qixi | Qīxī 七夕 | Two magpies, thread and a quiet star path | Nine |
| zhongyuan | Zhōngyuán 中元 | Low light, a still shore and remembrance | Ring addition, context selection |
| midautumn | Mondfest 中秋節 | Round moon and mooncake | Nine |
| chongyang | Chóngyáng 重陽節 | Chrysanthemum and ascent | Nine |
| xiayuan | Xiàyuán 下元節 | Still water as an editorial association with a Daoist observance | Context addition |
| dongzhi | Dōngzhì 冬至 | A bowl of tāngyuán in short winter light | Nine |

The eleven-motif initial coverage set is the Nine plus Frühlingsfest and
Zhōngyuán. Chúxī gets a standalone banner for its narrative value. Restrict
Buddha-Fest, Tiānkuàng, Zhōngyuán and Xiàyuán to appropriate editorial
contexts. A source from a particular temple or community documents that
tradition. Record the context and describe visual metaphors as
interpretations. Review Chinese characters in metadata with a speaker
familiar with the edition.

## Whole-banner art direction

Use the [artwork-first policy](../../Design/Artwork-Presentation.md).
Paint each panoramic scene as an autonomous image with a quiet, open
center and a continuous atmosphere. One festival motif governs the
entire picture through hue, light and structure. Place the main object
and one quiet supporting element near opposite sides where the
composition benefits. Lantern light may spread across the image.
The middle remains open without taking the form of a title panel.
Generate a text-free canvas. Present the localized heading and dates
outside the image. Keep the date, year animal, site name and solar-term
labels out of the paint layer. Favor thin ink, diffuse light, muted
pigments and natural ivory paper texture.

Both styles depict the same festival and setting with noticeably
different handling.

- **Xiěyì 寫意** uses economical, expressive brushwork, variable ink
  pressure, watery gradients and spare, recognizable shapes.
- **Gōngbǐ 工筆** uses sensitive fine contours, careful structures and
  translucent pigment layers. Keep the brushwork precise and soft
  enough to belong to the same collection.

The [Jiangnan Xiěyì](../../Assets/CalendarArt/solar-terms/regional-landscape-studies/v0/images/jiangnan-xieyi.jpg)
and [Jiangnan Gōngbǐ](../../Assets/CalendarArt/solar-terms/regional-landscape-studies/v0/images/jiangnan-gongbi.jpg)
January paintings establish paper, atmosphere and technique only. Use
the approved Xiěyì fest painting as the Gōngbǐ composition reference and
repaint the entire scene with ImageGen. Keep subject, color story and
scale recognizable in the matched pair. Use the new settings specified
in the briefs. A reference image never supplies raster parts to assemble
into the delivery artwork. Create one complete image per tool call.

## Calendar association and reserves

The catalog expresses three recurrence types. Lunar rules apply to the
regular numbered lunar month. Chúxī is the civil day before the first
day of the lunar year. The two solar observances use the Chinese civil
day of the corresponding solar term. The checked fixture is a frozen
planning snapshot of the HKO source. Keep future calendar resolution
with the date engine.

For a monthly banner, take the actual events in the displayed Gregorian
month under the Chinese date basis. Review the eligible motifs for that
edition and choose one. An edition can assign editorial precedence or
an explicit override, for example Lantern Festival as February 2027's
painting. The calendar retains each event independently. The same
banner ID can appear under different Gregorian months in different
years. With no suitable festival banner, use the same style from the
chosen SOLAR-R3 region and month when that edition is available. An
admitted default seasonal header can cover a pending SOLAR-R3 asset.

| Catalog | Lacking a chosen candidate in 600 months | Distribution by year |
|---|---:|---|
| Nine from the 2027 design | 184 | 28 years with 3, 10 with 4, 12 with 5 |
| Original 12 festival IDs | 164 | 36 years with 3, 14 with 4 |
| All 15 candidates | 33 | 33 years with 0, 6 with 1, 6 with 2, 5 with 3 |

The eleven-motif initial coverage set matches the 12-ID ring slot by
slot in this snapshot. With all 15 candidates eligible, the reserve months
are March (13), May (2), June (4), July (3), September (2) and November (9).
Keep all twelve seasonal banners selectable for restricted editions
and beyond the verified horizon. This sprint adds only the festival
paintings. SOLAR-R3 has its own production order.

## Production run

1. Read repository instructions and the ImageGen skill. Verify access
   to full-image generation and image references. Confirm the preflight
   command `python3 -B Tools/build_festival_production_plan.py --check`
   before creating the first image.
2. Start with **Laternenfest, Qīngmíng and Duānwǔ**. These six pilot images
   exercise luminous, reflective and river-festival compositions.
   Generate each Xiěyì candidate, review it and then generate its Gōngbǐ
   partner against the accepted composition. Review both together.
3. Produce the other 12 pairs and checkpoint each accepted pair. The
   first work order is 30 complete images. Retries are additional
   attempts with recorded corrections. Use distinctive treatments for
   works that could otherwise look alike, especially Chúxī vs Frühlingsfest
   vs Laternenfest, Lābā vs Dōngzhì and Qīngmíng vs Zhōngyuán vs Xiàyuán.
4. Save an accepted full source image for each artwork. If ImageGen is
   unavailable or the run is interrupted, record the exact jobs
   completed, source custody, remaining jobs and resumption order.
5. Assemble the two 15-banner editions, inspect every canvas, verify
   the complete manifest, and return a production branch and draft PR
   based on this briefing.

## Delivery and qualification

Use `Assets/CalendarArt/festivals/v1/<style>/<festivalId>.jpg` for exactly
30 originals. Contract is 2172 × 724 pixels, RGB with embedded sRGB,
JPEG q92, 4:4:4. Aspect-preserving normalization may crop balanced
margins and record its coordinates. Respect all subjects when composing
the frame. Re-render a bad crop with ImageGen. Keep source PNGs in
documented custody outside the runtime bundle. Keep existing inventories
independent.

- `catalog.json`: two edition IDs, 15 records each, stable motif ID,
  style, display names, editorial eligibility, image path and dimensions,
  byte count, source and delivery SHA-256, accepted attempt and reference
  digests. Dates and grouping derive from the planning catalog. Semantics
  identify the artwork by festival and style.
- `prompts.jsonl`: tool, exact prompt, reference paths and bytes'
  digests, source identifier, outcome and retry rationale per attempt.
- `qualification.json`: per-canvas structural and editorial checks,
  panel comparisons, rejected attempts, source custody and pending
  review. Candidate release requires owner visual approval and
  culturally informed Chinese editorial review.
- `previews/`: labeled 3 × 5 or 5 × 3 overview for each style, plus a
  paired comparison of all 15 motifs. Put text labels outside artwork.
  Use deterministic layout to assemble previews from completed banners.
- Add an independent production verifier. Check identity and 15 × 2
  coverage, one accepted source per work, distinct delivery and source
  bytes, reference integrity, image size, format, ICC and no missing or
  extra delivery paths. Keep the existing artwork policy, older catalogs
  and SwiftPM resource boundary.

Review at full size and at actual calendar banner scale. Verify readable
subject, coherent rendering and proportions, one festive visual
identity, distinguishable style, paper texture, atmospheric depth,
natural placement and gentle center. Check for spurious glyphs, seals,
figures or paraphernalia and record any cultural uncertainty. Use the
source notes, especially for devotional and remembrance art. Report final
counts, source hashes and review status with the production PR.
