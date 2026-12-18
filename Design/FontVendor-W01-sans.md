# FV-W01 — Sans source vendoring

**Date:** 2026-12-18  
**State:** SOURCE BYTES VERIFIED; candidate visual review pending; native/runtime approval HOLD.  
**Design basis:** [B01 approved shortlist](Typography-Catalog-Review-B01.md), [R1 taxonomy](Typography-Taxonomy-R1.md).  
**Source:** [Google Fonts commit 9710da1eacb3be272583c3224dcb70f9da6eadbb](https://github.com/google/fonts/tree/9710da1eacb3be272583c3224dcb70f9da6eadbb/ofl) (same baseline as historical Source Sans 3 source pins). Google Fonts distribution artifacts, not claimed to be the newest release of each independent upstream. Retain exact files and notices. No font modification.

## Result

11 families, 44 font binaries, 78 total source files, 18,725,120 font bytes (18,840,971 total source bytes). Every retrieved file matched the pinned upstream contents API byte count and Git blob identity, then received a SHA-256. All 44 parse with fontTools, report `fsType = 0`, and their internal family identity matches the selected family. The eleven exact per-family OFL-1.1 copyright/license files are included; metadata and any available upstream information / FONTLOG are retained. The embedding flag is not an independent rights determination.

| Selector | Family | Font files | Greek probe (all faces) |
|---|---|---:|---|
| `sans.source` | Source Sans 3 | 2 | Complete |
| `sans.plex` | IBM Plex Sans | 2 | Complete |
| `sans.libertinus` | Libertinus Sans | 3 | Complete |
| `sans.roboto` | Roboto | 2 | Complete |
| `sans.interface` | Inter | 2 | Complete |
| `sans.geometric` | Montserrat | 2 | Partial |
| `sans.grotesque` | Space Grotesk | 1 | Partial |
| `sans.humanist` | Fira Sans | 18 | Complete |
| `sans.rounded` | Quicksand | 1 | Partial |
| `sans.expanded` | Encode Sans Expanded | 9 | Partial |
| `sans.accessible` | Atkinson Hyperlegible Next | 2 | Partial |

All 44 passed the lock's basic Latin, Western Latin sample and punctuation probes; these finite samples are not a complete Unicode repertoire proof. Greek is the exact finite alphabet/tonos probe in the lock, not Greek shaping or polytonic coverage. A gap is an explicit QA finding, not a reason to synthesize replacement glyphs. Space Grotesk, Quicksand and Encode Sans Expanded have no italic files in the selected directory; do not synthesize italics or claim complete styles without a design decision. Roboto Flex and Jost remain optional comparison candidates outside this wave. Noto text fonts remain outside this shortlist.

## Reproduction

```sh
python3 Tools/verify_font_vendor.py Design/FontVendor-W01-sans.lock.json
# Optional Linux visual specimen (Pillow with RAQM; metadata labels use DejaVu Sans)
python3 Tools/render_font_sans_specimen.py --output /tmp/FontVendor-W01-sans-specimen.jpg
```

[Lock and per-file metadata](FontVendor-W01-sans.lock.json) · [Initial specimen](FontVendor-W01-sans-specimen.jpg) · [Vendored sources](../Vendor/Fonts/sans/).

The offline verifier checks source custody, including unexpected files. The specimen renders the exact candidate bytes via Linux FreeType/RAQM at common pixel sizes and selects variable wght=400/700 with other axes at default. Static weights are selected by nearest available upright style; neither specimen nor probe is native CoreText/SwiftUI or PDF/SVG rendering evidence. Font binaries remain outside the `GraphicsDesign` target's `Resources`; existing `fonts.json`, Package.swift, old R0 pins and all runtime behavior are deliberately unchanged.

## Next: FV-Q01 visual review (not yet a decision)

- Inspect every family at 12/16/24/36/72 equivalent pixel sizes, regular/bold and real italic when offered, normal paragraph and heading in equal optical conditions; include ambiguity (`Il1`, `O0`, `6/8/9`), diacritics, Greek and chart/calendar labels.
- Compare default Source Sans 3 to Plex, Inter, Roboto and Fira for functional overlap; compare Roboto with Roboto Flex before canonical mapping. Compare specialized Montserrat / Space Grotesk / Quicksand / Encode Expanded / Atkinson against intent, not just generic quality. Compare Jost only if a distinct modernist gap remains.
- Record per-family coverage policy, style completeness, actual width and legibility; define explicit fallback contracts or consider like-for-like alternatives if a required script is absent. Do not silently drop aesthetically distinct fonts just because one script is outside their scope.
- Validate native macOS/iOS/CoreText and portable rendering/embedding on the same bytes; record KEEP / REPLACE / HOLD and exact source replacements. Review completed separately before any default or resource installation.

After this category: `serif`, `slab`, `mono`, `condensed`, then the remaining approved R1 categories. Large and color assets are separate size/format work. A separate commit/PR per category preserves the review boundary.
