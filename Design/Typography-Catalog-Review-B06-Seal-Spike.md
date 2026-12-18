# Typography catalog review — B06 follow-up: enclosed lettering, postmark and seal spike

**Date:** 2026-12-18  
**Status:** Stamp classification decision accepted; two additional design candidates for user review, NOT admitted.  
**Related:** [R1 taxonomy](Typography-Taxonomy-R1.md) · [B06](Typography-Catalog-Review-B06.md) · [Stamp decision](Typography-Catalog-Review-B06-Stamp.md).

## Conclusion and boundary

No new primary class. Retain grunge.stamp (Frijole) and stamp as an orthogonal use/appearance tag. Postmark and Seal are future graphic composition roles by explicit user decision. Enclosures actually drawn into letterforms may belong under Effects; ornamental initials remain ornamental. Distinct from engine-rendered borders, curves, ink or relief. A stamp can use any otherwise appropriate font. The current accepted inventory remains 132 families across 18 of 21 classes; B07 math, emoji and language remain. Accepting both new proposals below would yield 134, not a new primary class.

## 1. Two proposed candidates, directly inspected

| Proposed selector | Family | Contribution |
|---|---|---|
| effects.enclosed | [Monofett](https://github.com/google/fonts/tree/main/ofl/monofett) — Vernon Adams | Each glyph is a rounded filled tile with knockout lettering; independent character tiles, not a perforated postal stamp. Strong for panel labels, markers and short display words. Monospaced metrics do not force a second primary membership. One Regular. |
| effects.highlight | [Zilla Slab Highlight](https://github.com/google/fonts/tree/main/ofl/zillaslabhighlight) — Typotheque for Mozilla | Reversed slab-serif text set against a continuous filled band baked into glyphs, including spaces; structurally distinct from separate Monofett cells. Regular and Bold. No separate Zilla Slab admission implied. |

![Direct rendering of original candidate fonts](Typography-Catalog-Review-B06-Seal-Specimen.png)

Rendered locally using Pillow/FreeType from the exact distributed TTFs; not a marketing mock-up or a cross-renderer qualification. Both families retain original source text; no need to change ordinary Latin letters into Unicode enclosed symbols. All three inspected styles have cmap entries for A–Z, a–z, 0–9, ÄÖÜäöüß and €; not a proof of complete Western coverage or shaping across engines. Negative letterforms extract the background as knockout, not independently selectable text/ground colors. Check antialias seams, tracking, word/line breaks, baseline and knockout contrast at qualification, especially for continuous bands. The comparison specimen shows occasional apparent seam/edge irregularities; these are not a guarantee of seamless rendering on every backend.

### Source custody

Distributor metadata and full OFL-1.1 texts inspected directly, exact original binary blobs decoded and inspected; original fonts are not added to this repository. Monofett is sourced from [upstream](https://github.com/googlefonts/monofett) commit `a1a60166b5db2c6676d0a0a7751fe378fff1af9e` according to distributor metadata. Its license reserves Monofett; Zilla Slab Highlight is sourced from [Mozilla upstream](https://github.com/mozilla/zilla-slab) commit `6dcec520f9b23ad7f380b7ce3e8072be95fe0004` according to distributor metadata. Preserve exact copyright/license notices and reserved-name conditions. No derived font created.

| Google Fonts path | Git blob SHA | Bytes | SHA-256 | cmap entries |
|---|---|---:|---|---:|
| ofl/monofett/Monofett-Regular.ttf | 861deadac067508541a8e4a94f62041235153d94 | 72328 | 1483f18841a24238172d6f3462a3ea790b7a3e6ca8bb55d404dede93669238d5 | 435 |
| ofl/zillaslabhighlight/ZillaSlabHighlight-Regular.ttf | 3c0008b666c8f3f93835eac1e601c1ce1b8a07ec | 275532 | 08606e6ffca9fa2b596337427a7dda1a9e4f8c5e0e0794672bd33a6e6ba3c467 | 519 |
| ofl/zillaslabhighlight/ZillaSlabHighlight-Bold.ttf | 3865613fb18a93a6893559de96a4a2abe02f812a | 271656 | 798c02f77a0dd1e8a1650f3193dc26427715eecc38c338937a44ed072728ec48 | 517 |

OFL blobs: Monofett `157dd93cb6319b9320f8a1e69b18a6ed156e2f99`, Zilla Slab Highlight `ddbfff444c3dbf5ae9d4f5018cad0adee620a9cf`. Both designs are intrinsic monochrome glyph outlines; their effects do not require a special enclosure feature. Monofett Regular GSUB includes aalt, ccmp, frac, locl, ordn, sups; GPOS mark/mkmk. Zilla Regular GSUB includes aalt, c2sc, case, crcy, dnom, frac, liga, lnum, locl, numr, onum, ordn, ornm, pnum, sinf, smcp, sups, tnum, zero. No claim that these offer arbitrary seal assembly.

## 2. External triangulation: the precise idea exists

| Source | Finding | Decision |
|---|---|---|
| [Deco Stamp](https://www.fonttoolbox.com/fonts/deco-stamp) (Chloe / Claude M. Derieppe) | Directory descriptions show each initial in a perforated postal stamp border, exactly the requested concept. Limited character repertoire. | EXCLUDED by user decision (2026-12-18); retain effects.postage as an unbound future design idea only. [Personal-use listing](https://font2s.com/fonts/4607/deco_stamp.html) conflicts with other freeware listings; user-supplied binary and info.txt now inspected (fsType 0x0002, no license grant); no author-verified permissive redistribution license. See [archived rights clearance evidence](Typography-Catalog-Review-B06-Deco-Stamp.md). |
| [Philatelligent](https://fontstruct.com/fontstructions/show/881643/philatelligent) by Aeolien/J. Gardiner | Designer explicitly describes framed uppercase and unframed lowercase, designed for envelope addresses. | [Noncommercial EULA](https://fontstruct.com/fontstructions/license/881643/philatelligent) prohibits redistribution and modification; not eligible. |
| [Stampilic](https://fontstruct.com/fontstructions/show/388983/stampilic) by lldaddy | Philately-inspired square hollow/zigzag lettering. | Linked license is [CC BY-ND 3.0](https://creativecommons.org/licenses/by-nd/3.0/); not suitable for our modification/redistribution-aware font policy. No binary inspected. |
| [SCUBED](https://fontstruct.com/fontstructions/show/1757450/scubed) by Guywah | Boxed pixel letters; author explicitly describes the effect. | [Exact OFL-1.1 license](https://fontstruct.com/fontstructions/license/1757450/scubed) verified on designer platform; reserve, binary not obtained/qualified. Compare with current Techno and Monofett instead of duplicating intents. |
| [Blackout](https://github.com/theleagueof/blackout) by Tyler Finck | Three open styles, incl. reversed Two AM, solid Midnight, stroked Sunrise. | Primary repo includes OFL-1.1 with RFN Blackout; comparison/reserve only; limited language repertoire per [foundry](https://www.theleagueofmoveabletype.com/blackout), not inspected in this spike. No reason to admit another reverse font yet. |
| [Monogram Circle](https://www.dafont.com/monogram-circle.font) | Multiple initial combinations rendered as circular monograms. | Personal-use demo, no open redistribution evidence. |
| [MFC Endeavor Monogram](https://cdn.fontbros.com/products/attachments/7012F/mfc_endeavor_guidebook.pdf) | Technical demonstration of OpenType ligatures that make interwoven two-character monograms; layer fonts for multicolor treatments. | Commercial comparison, not eligible without permissive package rights. |

FontStruct's [Stamp tag](https://fontstruct.com/gallery/tag/1612/Stamp) mixes weathered printing, pixel, envelope and framed display fonts; its Seal tag also includes unrelated script/symbol concepts. Font Squirrel targeted stamp/negative/reverse and family URL queries did not yield retrievable relevant direct pages in this spike. Do not equate retrieval limits with absence of fonts there. No fully verified open dedicated perforated postage-stamp or configurable round multi-letter seal font was found within this bounded search. There is no need to manufacture a new font class to cover these concepts.

## 3. OpenType versus a reusable graphic composition

- GSUB single/alternate substitutions (e.g. ss01 or salt where supported) can select a predesigned framed character without changing encoded content; predesigned monogram ligatures can use liga/dlig or contextual substitutions. GPOS can position marks/overlays. See [OpenType GSUB](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub).
- [COLR/CPAL](https://learn.microsoft.com/en-us/typography/opentype/spec/colr) can encode multicolored layered glyphs; COLRv1 adds gradients and transformations. Neither implies arbitrary content/layout or support across every renderer.
- [BabelStone Pseudographica](https://babelstone.co.uk/Fonts/Pseudographica.html), OFL-1.1 per author, supports combining enclosing marks such as U+20DD circle, U+20DE square and U+20DF diamond. Interesting Unicode coverage reserve, not another design-family admission; actual combining behavior, exact package, and renderer compatibility not verified. Use encoded enclosed characters only when semantically appropriate, never silently modify ordinary source text for decorative presentation.
- Composition presets can build graphical enclosures without needing font-specific alternates: Postmark (one/two circular rings, town/date, curved legend, optional cancellation lines), Seal (circular or shaped border, curved legend, initials/symbol, optional embossing), postage-style label (perforated/scalloped border, arbitrary text, icon/illustration). Separate controlled geometry and text, from optional paint such as distress, print impression and wax. Editable text and arbitrary qualified font choice, not arbitrary pre-authored monogram ligatures. For synthetic/legitimate user-defined designs only.
- Future Swift Composition Graphics / Temporal Graphics design work; no API/schema commitment, implementation, or new assets required now. Keep Effects for intrinsic glyph geometry; the use of a font inside a graphic preset does not alter its primary category.

## 4. Decision gate

Recommend Monofett and Zilla Slab Highlight for separate design acceptance under effects.enclosed and effects.highlight, respectively; leave remaining comparisons as reserves or exclusions. No new defaults, selector bindings or resource locks until user decision and later qualification. No release changes.
