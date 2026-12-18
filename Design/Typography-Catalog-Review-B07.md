# Typography catalog review — B07: Math, Emoji, Language

**Date:** 2026-12-18  
**State:** review proposal; not resource or runtime admission.  
**Prior:** [B06](Typography-Catalog-Review-B06.md), [R1 taxonomy](Typography-Taxonomy-R1.md). 132 design candidates across 18 of 21 classes were previously accepted. B06 seal-spike proposals are still separate; Deco Stamp remains excluded. No new top-level class.

## Review recommendation

| Selector | Family identity | Disposition |
|---|---|---|
| `math` / `math.default` | STIX Two Math | Reaffirmed by user as design default, OFL; pin exact OTF and qualify |
| `math.plex` | IBM Plex Math | Reaffirmed, OFL, coherent with Plex Serif |
| `math.libertinus` | Libertinus Math | Reaffirmed, OFL; OTF only until format regression resolved and exact file verified |
| `math.sans` | Lete Sans Math | **Proposed**; distinctive sans mathematics, current upstream Regular OTF 0.63 measured, OFL 1.1 |
| `math.tex` | New Computer Modern Math | **Reserve / optional** TeX aesthetic; meaningful structural candidate, current exact source package license must be matched before promotion |
| `emoji` / `emoji.default` | OpenMoji Color | Reaffirmed, CC BY-SA 4.0; preserve attribution and sharing obligations where applicable |
| `emoji.fluent` | Microsoft Fluent Emoji Color design | **Proposed, implementation HOLD**: MIT artwork and MIT community font build; exact color format/size/coverage and provenance gate; real 3D artwork separately available |
| `language.arabic` | IBM Plex Sans Arabic | Existing baseline, OFL |
| `language.hebrew` | IBM Plex Sans Hebrew | Existing baseline, OFL |
| `language.cjk` | Adobe Source Han Sans | Existing baseline, OFL, localized language/region forms |

Seven baseline identities plus two proposed additions (Lete and Fluent) would yield **141** across 21 classes when accepted. Optional New Computer Modern Math would make 142; two earlier proposed Effects identities remain outside these numbers. Do not mark the B07 proposals admitted before user review or change runtime locks.

## Math: executed table probe

OpenType MATH is not simply a Unicode repertoire. The probe parsed actual retrieved WOFF2 binaries (from the MathFonts test collection, not asserted to be the newest upstream release) and the current original Lete Regular OTF (v0.63). All 10 parsed binaries contain 56 MathConstants fields, MathVariants with vertical and horizontal constructions, and MathGlyphInfo. Exact file hashes, Git blobs, and more metrics are in [evidence](Typography-Catalog-Review-B07-Math-Evidence.json). Source tree hash for the MathFonts collection: `5e6e0e11dccc48e2e1f486a048ed98dcdd15b768`. Counts are structural indicators, not a correctness ranking or an executed layout test.

| Binary version | cmap | U+2200–22FF | U+2A00–2AFF | U+1D400–1D7FF | vertical/horizontal variants (base glyphs) | assemblies v/h | math-kern coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| STIXTwoMath-Regular.woff2 (Version 2.13 b171) | 4605 | 256 | 256 | 996 | 118/47 | 32/37 | 233 |
| IBMPlexMath-Regular.woff2 (Version 1.000) | 4382 | 256 | 256 | 996 | 125/51 | 49/43 | 392 |
| libertinusmath-regular.woff2 (Version 6.2) | 3147 | 214 | 17 | 616 | 34/24 | 15/22 | 0 |
| LeteSansMath.otf (Version 0.63) | 4518 | 256 | 245 | 953 | 89/44 | 32/38 | 859 |
| NewCMMath-Regular.woff2 (4.0) | 4308 | 256 | 256 | 996 | 162/86 | 45/71 | 620 |
| NewCMSansMath-Regular.woff2 (4.0) | 4186 | 256 | 256 | 996 | 160/86 | 45/71 | 516 |
| FiraMath-Regular.woff2 (Version 0.3.4) | 1566 | 158 | 3 | 440 | 40/6 | 18/6 | 0 |
| latinmodern-math.woff2 (Version 1.959) | 2045 | 237 | 26 | 945 | 94/86 | 43/71 | 0 |
| Euler-Math.woff2 (Version 0.70) | 3520 | 240 | 47 | 927 | 58/52 | 24/45 | 0 |
| LeteSansMath.woff2 (Version 0.44) | 4372 | 256 | 245 | 947 | 87/44 | 32/38 | 33 |

Lete Sans Math v0.63 is a Lato-derived sans math face (Regular and separate Bold upstream). The actual Regular OTF has all 256 positions of Mathematical Operators, 245 of 256 Supplemental Mathematical Operators, 89 vertical and 44 horizontal variant base glyphs, 32/38 assembly-bearing constructions and math kern coverage of 859 glyphs. It fills a substantial sans-math role; use for presentations, UI annotations and technical diagrams. Its OFL 1.1 is explicitly declared for the OTFs. Fira Math v0.3.4 is attractive but the sampled file has only 3 supplemental operator code points and is missing U+27E6, U+27E7 and U+22C8; not the preferred sans slot. New Computer Modern Sans Math is also structurally strong (sample: 160/86 constructions; both full operator blocks). It is a reserve, not another same-intent binding.

New Computer Modern Math (serif), the modern Computer Modern tradition, is a genuine alternate academic aesthetic. The sampled version has 162/86 constructions and both full operator blocks; Latin Modern Math v1.959 is a narrower alternate with 26 supplemental operator code points. Choose at most one TeX-style candidate if desired, preferably New Computer Modern Math. The probed MathFonts NewCM distributions include GFL notices, but CTAN lists **mixed GFL and GPLv3 with exceptions** for current NewComputerModern package 8.1.1. Verify current individual font license and exact upstream binary before promoting. Euler Math is interesting as a handwritten math aesthetic, but not necessary in the primary catalogue; reserve (sample 47 supplemental operators). No XITS addition needed for our current Western-oriented scope.

Libertinus Math: upstream [#571](https://github.com/alerque/libertinus/issues/571), [#594](https://github.com/alerque/libertinus/issues/594) report missing MATH and/or GSUB tables in certain recent TTF/WOFF2 distributions; the 6.2 sample has a MATH table, but it does not qualify 7.051. Obtain, hash and verify current original OTF. Do not substitute TTF from the same package by assumption. Preserve STIX as universal default; no silent switching of a formula among styles.

Sources: [MathFonts collection](https://github.com/mathfonts/mathfonts.github.io), [Lete upstream](https://github.com/abccsss/LeteSansMath), [New Computer Modern CTAN](https://ctan.org/pkg/newcomputermodern), [Plex](https://github.com/IBM/plex), [Libertinus](https://github.com/alerque/libertinus), [STIX](https://github.com/stipub/stixfonts).

## Emoji: one meaningful contrast, not an assortment of similar sets

- OpenMoji Color is the unchanged visual default: graphic outline style, suitable for visual notation. Its [font builds](https://github.com/hfg-gmuend/openmoji/tree/master/font) include separate COLRv0, COLRv1, sbix, CBDT and OT-SVG combinations. One design identity; multiple deployment representations. CC BY-SA 4.0, preserve attribution/license and applicable share-alike requirements for modified artwork/font.
- Microsoft's [Fluent Emoji official repository](https://github.com/microsoft/fluentui-emoji) has MIT-licensed artwork, including 3D raster images (PNG), Color vector artwork (SVG), Flat and High Contrast. The Color artwork uses gradients and is the useful contrasting 3D-like vector style. Do not equate the separate 3D PNG art with the SVG Color font.
- [Fluent Emoji Webfont](https://github.com/tetunori/fluent-emoji-webfont) v0.8.5 is a community, not Microsoft, font build. Repo LICENSE is MIT; preserve both upstream and derivative notices. It publishes TTF and split WOFF2. `build_ttf01.sh` uses nanoemoji `glyf_colr_1` on SVG, `build_ttf02.sh` applies maximum_color with bitmaps. Listed full `dist/FluentEmojiColor.ttf` size: 87,758,820 bytes. Not downloaded or renderer-tested. The actual flat, high contrast, and inverted styles are not separate catalogue candidates.
- [iebb/emojifonts](https://github.com/iebb/emojifonts) documents an sbix build of the Fluent color webfont based on conversions of its CBDT bitmaps. This is a useful implementation lead for CoreText, not independently tested or evidence of the original 3D PNG asset set. Alternatively build from the official 3D PNGs for authentic 3D assets, with a reproducible mapping and license; do not silently substitute the bitmap artwork for the gradient vector font. Confirm size, export, and color rendering before shipping. The semantic intent is an opt-in Fluent style, not a guarantee of runtime coverage until qualified.
- Microsoft's shipped [Segoe UI Emoji](https://learn.microsoft.com/en-us/typography/font-list/segoe-ui-emoji) is a separately licensed Windows/Office font, not the MIT graphics repository. No redistribution of that system file.
- JoyPixels (formerly EmojiOne) is excluded: [current licensing](https://joypixels.com/license) v11 Free is restricted, fonts for commercial deployment need separately licensed plans. MIT toolkit code cannot authorize artwork. Historical EmojiOne 2 / [EmojiTwo](https://github.com/EmojiTwo/EmojiTwo) CC BY 4.0 fork is a reserve only: older repertoire/sequence gaps. Twemoji flat artwork is another open comparison, but insufficient added intent for this shortlist. Noto remains excluded by explicit design choice.

Qualify each selected color font via Unicode emoji sequence data (not scalar cmap only), ZWJ, modifiers, keycaps, flags, VS15/VS16, glyph substitution, color table(s), rendering in SwiftUI/CoreText and target export paths, sizes and coverage, and explicit fallback behavior. No accidental system emoji on missing runs. Verify exact upstream license + notices. For true bitmap 3D distinguish resolution and scaling limitations from vector SVG.

## Language: deliberate three-selector scope

Use the existing script-based candidates ([IBM Plex](https://github.com/IBM/plex), [Source Han Sans](https://github.com/adobe-fonts/source-han-sans)), not a cross-product of scripts and all 21 stylistic categories. Use a single Western design vocabulary with correctly shaped script runs. Language is the contextual resolver exception, no global arbitrary default. `language.cjk` remains a family identity with regional implementations; `lang` is separate metadata.

| Language tag | Resolved variant |
|---|---|
| ar | Plex Sans Arabic |
| he | Plex Sans Hebrew |
| ja | Source Han Sans Japanese |
| ko | Source Han Sans Korean |
| zh-Hans (e.g. zh-CN) | Source Han Sans Simplified Chinese |
| zh-Hant-TW | Source Han Sans Traditional Chinese Taiwan |
| zh-Hant-HK | Source Han Sans Traditional Chinese Hong Kong |

Arabic must shape contextually (joining, diacritics, marks, GSUB/GPOS); Hebrew niqqud and bidi ordering must be verified (mixed LTR names, numbers, punctuation, parentheses). No reversing strings. CJK ideographic unification can share code points despite distinct preferred glyph shapes, so retain content-level BCP 47 tag and choose exact locale face; fail diagnostically if ambiguous. Do not pick Chinese for unknown Han text or apply forced RTL at entire-document level. Establish a compact packaged regular/bold strategy, exact byte-size and subset/license checks; five CJK regional implementations do not add five separate semantic candidates. No full language localization, vert typesetting, more script coverage, or unsupported all-language promise.

## Reproduction

Fetch the exact Git blobs named in the evidence into a scratch directory with the corresponding filenames; verify SHA-256. Run the following probe on those files with Python 3.13, fontTools 4.57.0 and brotli installed (`python probe.py FONT_DIR`). The probe is the same computation used here, with the input directory parameterized.

```python
from fontTools.ttLib import TTFont
import json, hashlib, pathlib, sys
def countcov(e,n):
    x=getattr(e,n,None)
    return len(x.glyphs) if x else 0
results=[]
for p in sorted(pathlib.Path(sys.argv[1]).glob('*.woff2')) + sorted(pathlib.Path(sys.argv[1]).glob('*.otf')):
 f=TTFont(p)
 t=f['MATH'].table; m=t.MathVariants; g=t.MathGlyphInfo; c=f.getBestCmap(); n=f['name']
 record=dict(file=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),version=n.getDebugName(5),glyphs=len(f.getGlyphOrder()),cmap=len(c),
 math_constants=len(vars(t.MathConstants)),vertical=m.VertGlyphCount,horizontal=m.HorizGlyphCount,
 vertical_assemblies=sum(i.GlyphAssembly is not None for i in m.VertGlyphConstruction or []),
 horizontal_assemblies=sum(i.GlyphAssembly is not None for i in m.HorizGlyphConstruction or []),
 italic_corrections=countcov(g.MathItalicsCorrectionInfo,'Coverage'), top_accents=countcov(g.MathTopAccentAttachment,'TopAccentCoverage'),
 kern=countcov(g.MathKernInfo,'MathKernCoverage'),extended_shapes=countcov(g,'ExtendedShapeCoverage'),
 alphanum=sum(0x1d400<=k<=0x1d7ff for k in c),operators=sum(0x2200<=k<=0x22ff for k in c),supp_ops=sum(0x2a00<=k<=0x2aff for k in c),
 sample_missing=''.join(x for x in '∑∫∬∭∮∯∰∏∐√∛∜∂∇∞∠∥⊕⊗⟨⟩⟦⟧⋈⋯⇌⟶⟹' if ord(x) not in c),license_url=n.getDebugName(14))
 results.append(record)
print(json.dumps(results,indent=2,ensure_ascii=False))
```

## Admission follow-up

Confirm user decisions and update canonical design-side shortlist first. Next pin original release/commit, font face/PostScript name/version, exact source hash, license and resource type; qualify real MATH layout in Swift Math (stretch assemblies, accents, roots, fractions, scripts, large operators, kern), native and export color behavior, mixed bidi and language-specific glyph selection. No binaries added here; no runtime binding, no CI/render tests executed.
