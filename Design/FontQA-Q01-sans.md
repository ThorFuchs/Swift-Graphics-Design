# FV-Q01 — Sans visual and technical quality review

**State:** Linux specimen and metrics review complete; recommendations pending user confirmation; source and runtime admissions remain distinct.  
**Date:** 2026-12-18  
**Baseline:** [FV-W01 vendoring](FontVendor-W01-sans.md), commit `ac295c68284ffc7d5943fb2668efc8650bd1cba6`. No vendor bytes, R1 bindings or current SwiftPM/runtime resources changed.  
**Evidence:** [metrics](FontQA-Q01-metrics.json) · [original candidate lock](FontVendor-W01-sans.lock.json) · [comparison-only source lock](FontQA-Q01-comparators.lock.json) · [proposed decisions](FontQA-Q01-decisions.json).

## Specimens

- [Sans, sheet 1](FontQA-Q01-sans-1.jpg) and [sheet 2](FontQA-Q01-sans-2.jpg): all 11 at 12/16/24/36/72 px, weight 400 and 700, true italic at 24 px where available, no synthesized italics.
- [Calendar/chart labels, matched x ink height](FontQA-Q01-optical.jpg): approximate normalization to 14 px lowercase x ink height, actual effective sizes 25–27 px; tabular figures enabled where measurable.
- [Roboto classic vs. Flex](FontQA-Q01-roboto.jpg): controlled width, optical size and actual italic vs. slant.
- [Focused alternatives](FontQA-Q01-alternatives.jpg): original design first, alternate fonts explicitly outside the admitted catalog.

Rendered on Linux using the exact hash-verified stock fonts, Pillow 13.0.0, FreeType 2.14.3, RAQM 0.11.0, fontTools 4.61.1. All images were rendered and visually inspected. Metadata labels use DejaVu Sans; samples have no font fallback. Equal pixel sizes and matched x-ink height are two different baselines, not guarantees of equal perceived size. Measurements are specific to these files, size and settings; no claim of native Apple, accessibility conformance, broad Greek language coverage or portable export validation. Greek status is a finite cmap probe across all faces.

## Decision table (recommendation, not executed)

| Selector | Candidate | Recommendation | Visual / functional rationale |
|---|---|---|---|
| `sans.source` / provisional default | Source Sans 3 | KEEP | Restrained, compact, friendly-neutral default; strong text/label performance. Complete Greek probe, true italic, default tabular digits. |
| `sans.plex` | IBM Plex Sans | KEEP | Technical, characterful, clear forms; complete Greek, true italic, default tabular figures. |
| `sans.libertinus` | Libertinus Sans | KEEP | Bookish / editorial forms noticeably distinguish it from UI sans; only three files/specific styles, but regular, bold and italic verified. Complete Greek, default tabular figures. |
| `sans.roboto` | Roboto classic | KEEP | Broad neutral usable portfolio; Greek and real italic; default tabular. Flex remains a research reserve, not a second canonical Roboto. |
| `sans.interface` | Inter | KEEP | High x-height appearance, strong screen/UI rhythm, broad Greek and true italic; enable `tnum` where aligned figures are needed. Isolated I/l masks identical at 16 px in tested regular style; not the specialist for identifiers. |
| `sans.geometric` | Montserrat | KEEP with explicit scope | Broad, elegant, distinctive geometric headline proportions; true italic, tabular via `tnum`. Greek gaps; use supported Western Latin for this role unless an explicit alternate is selected. Jost did not solve Greek; Manrope is narrower and loses true italic. |
| `sans.grotesque` | Space Grotesk | KEEP with explicit scope | Distinctive technological letterforms and digits; `tnum` works. Greek incomplete, no real italic. Manrope is the strongest broad-script alternative here but has less distinctive shapes, lacks real italic and identical isolated I/l masks at 16 px. Commissioner has Greek and native slant axis, but no measurable tabular figures in tested configuration. |
| `sans.humanist` | Fira Sans | KEEP | Humanist, slightly compact, good technical labels; Greek, real italic; `tnum` alignment. Source custody includes 18 static files, later delivery sizing is separate. |
| `sans.rounded` | Quicksand | REPLACE with Comfortaa (proposed) | Closest rounded visual character of tested candidates while solving the Greek gap. Comfortaa is broader and slightly more expressive; neither offers real italic or demonstrated tabular figures. Rounded headings / decorative roles only, not numeric tables. Quicksand remains in historical/source custody until approval. |
| `sans.expanded` | Encode Sans Expanded | KEEP with explicit scope | Intentional wide face, visibly distinct in calendar headings; `tnum` works, Greek gaps, no real italic. Roboto Flex wide preset is a good future controls experiment, not a silent selector substitution. |
| `sans.accessible` | Atkinson Hyperlegible Next | KEEP with explicit scope | Distinct digit/letter forms (especially slashed zero, differentiated I/l/1) in specimen and real italic; `tnum` works. Greek incomplete; Inclusive Sans and Lexend don't solve that. Do not promise Greek accessibility from a Latin-only tested face. |

**Recommendation:** retain 10 of the 11 current identities (6 broad-scope candidates, 4 Western-Latin/specialized candidates) and swap `sans.rounded` to Comfortaa after explicit confirmation; still 11 design identities, 7 passing the finite Greek probe. If the policy instead requires Greek in every named sans selector, the four restricted candidates above remain HOLD, not automatically replaced or silently fallen back. Manrope is a specific further option for `sans.grotesque` or `sans.geometric`, not both automatically. Preserve uniquely useful visual identities. User confirmation required for the proposed semantic mapping and specialized-scope policy. No changes to the runtime catalog or vendor wave in this review.

## Measured comparisons

All primary faces passed existing finite Latin/Western Latin and punctuation probes; six also passed the Greek probe. At 24 px upright wght=400, the chosen body string is 433.50 px in Source Sans 3 (smallest of the current selection), 525.92 px in Encode Sans Expanded (largest for this particular string). Four primary families have default tabular figures in this test (Source Sans 3, Plex Sans, Libertinus Sans, Roboto), six more support tabular advances with `tnum` (Inter, Montserrat, Space Grotesk, Fira Sans, Encode Sans Expanded, Atkinson). Quicksand does not. This checks actual shaped digit advances, not just presence of a feature tag. For visual ambiguity, exact isolated raster mask equality at 16 px was found for I/l in Inter and Manrope. That test does not measure overall reading performance.

### Roboto classic / Roboto Flex

| 24 px body, wght 400 | Advance |
|---|---:|
| Classic default | 473.11 px |
| Flex opsz 14, wdth 100 | 475.70 px |
| Flex opsz 72, wdth 100 | 388.28 px |
| Flex opsz 14, wdth 151 | 531.08 px |
| Encode Sans Expanded regular | 525.92 px |
| Classic real italic | 459.66 px |
| Flex slnt -10, opsz 14 | 475.70 px |

Classic and Flex default sample widths differ by ~0.5%, but Flex's optical-size setting changes shape and metrics dramatically: layout/export contracts must explicitly choose and propagate variation coordinates. Flex has 13 axes, `wght` 100–1000, `wdth` 25–151 and `opsz` 8–144; its `slnt` axis is not a dedicated italic face. Greek probe and tabular digits pass. At maximum tested width it is ~1.0% wider than Encode Expanded on this string. The 1.79 MB Flex file is a legitimate future specialist, but not a full compatible replacement for the two classic files (1.02 MB) or separate canonical family by implication.

### Targeted alternative discovery

Eight exact comparison families, 35 source files, downloaded locally and hash-checked; their binaries are not added to `Vendor/Fonts`. All sources pinned to the same Google Fonts commit; per-family license, actual filename, URL and hashes are in the comparator lock. They are NOT new design admissions.

| Group | Comparator | Greek probe | Review |
|---|---|---|---|
| geometric | Jost | Partial | Futura-like character, no Greek solution; retain reserve only. |
| geometric/grotesque | Manrope | Complete | Clean, contemporary shapes; no real italic, tabular via `tnum`, isolated I/l match. Consider when Greek is a hard requirement. |
| grotesque | Commissioner | Complete | Nice expressive family with flare/volume and slant axis; no isolated ambiguity found, but tabular advances not demonstrated. Reserve. |
| rounded | **Comfortaa** | Complete | Strong replacement for Quicksand: similar playful rounded monoline geometry; body text 537.91 vs 479.44 px = +12.2% on measured string; no italic/tabular. |
| rounded | Nunito | Partial | Attractive soft design with true italic/default tabular digits, but no Greek solution at pin. Reserve. |
| accessible | Inclusive Sans | Partial | Strong differentiation, but Greek and punctuation probe gaps. |
| accessible | Lexend | Partial | Wider appearance; does not resolve Greek. |
| Roboto | Roboto Flex | Complete | Preserve as variable-axis research reserve, no substitution. |

## Reproduction and remaining gates

```sh
python3 Tools/verify_font_vendor.py Design/FontVendor-W01-sans.lock.json
python3 Tools/fetch_font_qa_comparators.py /tmp/fv-q01-comparators
python3 Tools/fetch_font_qa_comparators.py /tmp/fv-q01-comparators --offline
python3 Tools/render_font_sans_qa.py --comparator-root /tmp/fv-q01-comparators --output-dir /tmp/fv-q01-specimens
```

Requires Python 3, fontTools, Pillow with RAQM and DejaVuSans label font. No automatic fallback, style synthesis, programmatic font editing, font install or resource bundling. Comparator retrieval verifies exact pinned bytes and will not overwrite mismatched existing files.

Next gate after user approval: vendor the selected Comfortaa originals into the active reviewed selection using a new lock revision and retained old evidence; re-render with updated candidate identity; native CoreText / SwiftUI plus portable/export metrics on the same bytes and OpenType feature/axis behavior. Explicitly define error or user-selected fallback for unsupported glyphs, never a hidden automatic replacement. Keep Source Sans 3 as provisional default until actual runtime admission. Continue category waves on `serif` once design closure is agreed.
