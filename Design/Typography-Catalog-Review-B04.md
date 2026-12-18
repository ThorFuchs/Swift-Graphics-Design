# Typography catalog review — B04: Graffiti, Blackletter, Display

**Date:** 2026-12-18
**Status:** DESIGN SHORTLIST ACCEPTED (user review, 2026-12-18), including supplement decisions — no runtime/resource admission; all provisional defaults, conditional qualifications and reserve/hold distinctions remain subject to qualification.
**Related:** [Frozen taxonomy R1](Typography-Taxonomy-R1.md) · [B01](Typography-Catalog-Review-B01.md) · [B02](Typography-Catalog-Review-B02.md) · [B03](Typography-Catalog-Review-B03.md).

## 1. Scope and classification

B01 (27), B02 (18), B03 (20, including user-selected handwritten.uncial) are design-side shortlists, totaling 65 distinct identities. B04 initially proposed 23; the accepted supplement adds Missaali and GFS Nicefore, for 25 B04 identities (4 + 8 + 13), and 90 overall across 11 of 20 categories. Four original B04 non-Google-Fonts package candidates plus these two supplement additions remain subject to exact license-bearing distribution and coverage qualification. GFS Eustace is selected in principle for the B05 ornamental review, not counted here. Count shortlists, not shipped families; alternatives, aliases, weights, optional layers, and file formats are not additional families. The user's updated working aspiration is approximately 100 curated families; not an exact quota, not an absolute cap, and not a reason to admit near duplicates. The remaining categories may make the final shortlist modestly exceed 100 before specimen-based consolidation.

- graffiti: intentional urban street lettering, not generic handwriting or comic dialogue. Spray-painted visual language is the rationale for graffiti.spray; destructive distress without an urban intent belongs in grunge/effects instead.
- blackletter: the broken-letter traditions (not synonymous with Fraktur alone), faithful revivals and intentional modern reinterpretations. Canonical technical class retained; German display label: Gebrochene Schriften (optional subtitle Fraktur & Gotik). Neither a generic historic nor a retro category.
- display: typography purpose-designed for large size, graphic impact, headlines, poster composition and title lettering, including dedicated display members of a superfamily. This is not a catch-all for every font suitable for a title: readable body serif, condensed functional fonts, decorative initials, comic, stencil, and effect families retain their primary classes. Width and weight are also properties; their presence alone does not determine class.
- All defaults below are candidates. Bare class and class.default are equivalent only after explicit binding, with named default aliases such as blackletter.fraktur and display.black counted once. No selector/source-lock changes in this review.

## 2. Graffiti — 4 design-accepted families

| Selector | Family | License evidence and intent |
|---|---|---|
| graffiti.default | Sedgwick Ave | OFL-1.1 package; expressive authentic urban handstyle; direct Google Fonts source |
| graffiti.bubble | Bubblez Graffiti | Designer reports OFL-1.1; rounded inflated throw-up-like lettering, regular and italic; conditional on exact archive/coverage |
| graffiti.angular | Graffiti Treat | Designer explicitly placed design in public domain in 2020; CC0 designation to verify in original package; pointed interlocking street lettering; optional two layer files; conditional on exact archive/coverage |
| graffiti.spray | Rubik Spray Paint | OFL-1.1 package; spray rendered edge/shape, character rather than generic grunge; large outline budget; from Rubik Filtered |

Sources: [Sedgwick Ave upstream](https://github.com/googlefonts/sedgwickave), [Bubblez author](https://ggbot.itch.io/bubblez-graffiti-font), [Graffiti Treat author history](https://typodermicfonts.com/between-the-lines/stories/graffiti-treat/), [Rubik Filtered](https://github.com/NaN-xyz/Rubik-Filtered). Sedgwick Ave Display and Degrassi are comparison reserves, not automatic duplicate slots. Octin Spraypaint compare with stencil and grunge; Nosifer Caps consider in effects if warranted. The Adobe Fonts listing of a proprietary family named Graffiti is not proof of redistributability.

## 3. Blackletter — 8 design-accepted families

| Selector | Family | License evidence and intent |
|---|---|---|
| blackletter.fraktur (default) | UnifrakturMaguntia | OFL-1.1 package; classical Fraktur, historically informed ligatures |
| blackletter.textura | Pirata One | OFL-1.1 package; compact modern Textura-inspired broken lettering |
| blackletter.schwabacher | Offenbacher Schwabacher CAT | Peter Wiegel's historical revival; author/profile distribution lists OFL; conditional original archive, license, mapping and shaping |
| blackletter.rotunda | Mala Tempora Currunt | Michele Casanova's revival of the rotunda tradition; secondary listing says OFL; conditional authoritative license-bearing archive, mapping and shaping |
| blackletter.heavy | UnifrakturCook | OFL-1.1 in the currently inspected Google Fonts package; heavy Koch-inspired blackletter, contrast to Maguntia's regular classical treatment |
| blackletter.geometric | Germania One | OFL-1.1 package; modern geometric Fraktur/Bauhaus interpretation |
| blackletter.hybrid | Grenze Gotisch | OFL-1.1 package; blackletter capitals and expressive lowercase, nine weights and variable font |
| blackletter.manuscript | Missaali | OFL per CTAN font package; historical late-medieval Textura, liturgical manuscript/book aesthetic; limited modern repertoire; exact package/binary qualification pending; [supplement](Typography-Catalog-Review-B04-Supplement.md) |

Sources: [Unifraktur project](https://unifraktur.sourceforge.net/), [Offenbacher Schwabacher CAT](https://www.1001fonts.com/offenbacherschwabachercat-font.html), [Mala Tempora Currunt](https://fontesk.com/mala-tempora-currunt/), [Grenze Gotisch](https://github.com/Omnibus-Type/Grenze-Gotisch), [Germania One](https://fontsource.org/fonts/germania-one/about). Google package for Cook is specifically OFL-1.1; do not extrapolate to older different distributions. Rotunda Pommerania is a comparison reserve; reported unconventional dollar mapping and missing euro warrant caution. These styles are not interchangeable, and display use is not a substitute for language coverage.

Historical long s, ligatures and contextual variants must remain a rendering decision, never rewrite the source text; preserve exact Unicode, language and cluster mappings, validate optional/required shaping and ZWNJ behavior with German test strings. Do not confuse blackletter typography with Unicode mathematical Fraktur symbols. Reject legacy encodings, unmapped characters or silently substituted glyphs; explicit, scoped admission of display profiles is allowed after verification.

## 4. Display — 13 design-accepted families

| Selector | Family | License / intent |
|---|---|---|
| display.black (default) | Archivo Black | OFL-1.1; baseline, general heavy headline / poster sans |
| display.condensed-black | Anton | OFL-1.1; W2, concentrated heavy headlines, distinguish from functional Condensed |
| display.tall-caps | Bebas Neue | OFL-1.1 (open edition, not commercial Pro); baseline sans.condensed-caps moved here, tall all-cap headline language |
| display.block | Bungee | OFL-1.1; baseline architectural block signage, horizontal as well as native vertical setting |
| display.slab-vintage | Ultra | Apache-2.0; baseline, rounded/bracketed vintage wood-type-influenced poster slab |
| display.slab-black | Alfa Slab One | OFL-1.1; W2, dense, heavy Egyptian slab; compare against Ultra in side-by-side specimens |
| display.wide-caps | Syncopate | Apache-2.0; baseline sans.wide-caps moved here, expansive low-profile caps for geometric titles |
| display.editorial | Playfair Display | OFL-1.1; from serif.display; refined high-contrast large editorial titles, not the separate Playfair family |
| display.inscriptional | Cinzel | OFL-1.1; from serif.inscriptional; classical Roman inscriptional display, distinguish from ordinary serif |
| display.libertinus | Libertinus Serif Display | OFL-1.1; accepted superfamily slot, purpose-made large-size derivative of Libertinus Serif |
| display.fine | Instrument Serif | OFL-1.1; newly identified fine, narrow sophisticated display serif with italic; not functional condensed text |
| display.fatface | Abril Fatface | OFL-1.1 standalone family, contrast and typographic mass; do not extrapolate to commercial Abril siblings |
| display.byzantine | GFS Nicefore | Greek Byzantine majuscule design, OFL-1.1 per Fedora; explicit Greek display setting, not a language default; exact original archive and shaping qualification pending; [supplement](Typography-Catalog-Review-B04-Supplement.md) |

Sources: [Bungee original project](https://github.com/djrrb/Bungee), [Bungee specimen](https://djr.com/bungee), [Instrument Serif original](https://github.com/Instrument/instrument-serif), [Libertinus original](https://github.com/alerque/libertinus). See exact Google Fonts package license files below for the other rows. Neither Bungee companion/layer/color variants nor Bebas Neue Pro are automatically included; consider Bungee optional layers as part of the one logical display family, not a second primary class. Compare Fraunces (soft/expressive serif) and Gravitas One as reserves; no forced extra slots. Monoton goes to a future techno/effects review, not another Display slot. Black Ops One waits for stencil. Ultra's historical influence does not force the retro category; its dedicated poster slab role dominates. Revisit near-duplicate selection after common specimens, especially Ultra/Alfa, Playfair/Instrument/Abril versus Bodoni Moda.

## 5. License evidence and sourcing discipline

The following actual metadata and accompanying license files were retrieved from the Google Fonts repository (main at research time; Git blob identifiers make evidence addressable). OFL permits embedding and distribution with its conditions, including copyright/license preservation and reserved font name constraints if modified; Apache-2.0 retains applicable copyright, license and NOTICE requirements. CC0/public-domain assertions must be checked against the exact author distribution, not an arbitrary mirror. Adobe Fonts is an important discovery surface but ordinary subscription terms do not grant application bundling or transfer of font files: [Adobe licensing FAQ](https://helpx.adobe.com/fonts/web/font-licensing/font-licensing.html). Use separately downloadable open-licensed versions only. These are review witnesses, not a complete provenance/source-lock with release tags, SHA-256, license notice inventory, all binaries, redistribution approval and validation.

| Directory | License read | License blob SHA | Files listed in metadata |
|---|---|---|---|
| sedgwickave | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/sedgwickave/OFL.txt) | `7406b067003750629e584e523d4da0369e95b915` | `SedgwickAve-Regular.ttf` |
| rubikspraypaint | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/rubikspraypaint/OFL.txt) | `1e2235d7815818ef7bddbb86da9727aa22c3b40f` | `RubikSprayPaint-Regular.ttf` |
| unifrakturmaguntia | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/unifrakturmaguntia/OFL.txt) | `2794d29c2d604ba1b2fc485f1819b5400d51d8d2` | `UnifrakturMaguntia-Book.ttf` |
| unifrakturcook | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/unifrakturcook/OFL.txt) | `2c2ff5d3ca7bbf02cdbe68ee55e85303aea8820f` | `UnifrakturCook-Bold.ttf` |
| pirataone | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/pirataone/OFL.txt) | `95567022273df256dff774d71cfec7ff7db639ca` | `PirataOne-Regular.ttf` |
| germaniaone | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/germaniaone/OFL.txt) | `1b7d360a5db16e87a0f061f68652db86a36b273a` | `GermaniaOne-Regular.ttf` |
| grenzegotisch | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/grenzegotisch/OFL.txt) | `03e84a8b44d4ec69dfe1a3e66481623c898c5a81` | `GrenzeGotisch[wght].ttf` |
| archivoblack | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/archivoblack/OFL.txt) | `8894736938f94c6c7a81f27501f26151c412fcbc` | `ArchivoBlack-Regular.ttf` |
| anton | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/anton/OFL.txt) | `93feddee37145696e123ea65a6772cab09663f9e` | `Anton-Regular.ttf` |
| bebasneue | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/bebasneue/OFL.txt) | `da9571488f44176ef90d7f10c0f402c8be74db67` | `BebasNeue-Regular.ttf` |
| bungee | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/bungee/OFL.txt) | `6f47072f01b8698301896b247b7087c023a4da2d` | `Bungee-Regular.ttf` |
| ultra | [Apache-2.0](https://github.com/google/fonts/blob/main/apache/ultra/LICENSE.txt) | `d645695673349e3947e8e5ae42332d0ac3164cd7` | `Ultra-Regular.ttf` |
| alfaslabone | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/alfaslabone/OFL.txt) | `211557706419756d1f526285f044e27a39f9466f` | `AlfaSlabOne-Regular.ttf` |
| syncopate | [Apache-2.0](https://github.com/google/fonts/blob/main/apache/syncopate/LICENSE.txt) | `d645695673349e3947e8e5ae42332d0ac3164cd7` | `Syncopate-Regular.ttf`, `Syncopate-Bold.ttf` |
| playfairdisplay | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/playfairdisplay/OFL.txt) | `13153890847ba9bde8a852596d1515261156e474` | `PlayfairDisplay[wght].ttf`, `PlayfairDisplay-Italic[wght].ttf` |
| cinzel | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/cinzel/OFL.txt) | `afdfd1412be934fe7cc40a5a2c5e06e354c44dcf` | `Cinzel[wght].ttf` |
| instrumentserif | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/instrumentserif/OFL.txt) | `669ce7917bec662fcf7244d37f49c4277f6fbd73` | `InstrumentSerif-Regular.ttf`, `InstrumentSerif-Italic.ttf` |
| abrilfatface | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/abrilfatface/OFL.txt) | `f2bc42418bb3dff2b0ccfc90308cb46845e03b5e` | `AbrilFatface-Regular.ttf` |
| libertinusserifdisplay | [OFL-1.1](https://github.com/google/fonts/blob/main/ofl/libertinusserifdisplay/OFL.txt) | `b0b852449835b76205f30d49e406652cf17cf842` | `LibertinusSerifDisplay-Regular.ttf` |

## 6. Direct font file evidence

Read 14 actual regular/first listed font binaries via GitHub contents; enumerated Unicode cmap format 4/12 (Unicode and Windows Unicode subtables). ASCII = U+0020–U+007E. German witness = ÄÖÜäöüßẞ€„“– (12); Greek witness = 69 common modern Greek uppercase/lowercase/accent forms. This detects encoded mappings/nonzero glyph IDs, not typographic shape, correct case distinction, visual quality, shaping or full Western Latin coverage. No synthetic fallback. Table only describes the given file; not other faces nor original author releases.

| Family | Binary Git blob SHA | Bytes | ASCII | German | Greek | vhea/vmtx | selected GSUB tags |
|---|---|---:|---:|---|---:|---|---|
| sedgwickave | `c7b1bdfa70b358d004db0899a21d9badb1882f48` | 145332 | 95/95 | 12/12 | 0/69 | no | liga, locl |
| rubikspraypaint | `bd4496543143278bf1e1e195e8f287b893af1a2c` | 941576 | 95/95 | 11/12 (missing ẞ) | 0/69 | no | liga, locl |
| unifrakturmaguntia | `6429ce25445be1568534f5bd7f2b42f42fb6ff17` | 88508 | 95/95 | 12/12 | 0/69 | no | hlig, liga |
| unifrakturcook | `cf9a8f9d6f089a380e917fa7f557e6075b3f260c` | 42688 | 95/95 | 12/12 | 0/69 | no | — |
| pirataone | `fadd34f3634d524a4f1ec6295c3ca273ed1db7d5` | 56316 | 95/95 | 11/12 (missing ẞ) | 1/69 | no | — |
| germaniaone | `bd83f36e4de3b73028b0ab07b5129674fb4c5000` | 33240 | 95/95 | 11/12 (missing ẞ) | 1/69 | no | — |
| grenzegotisch | `5d093c0a18ebe84b594dd0175e435693d1a48c43` | 193492 | 95/95 | 12/12 | 4/69 | no | dlig, liga, locl, salt |
| archivoblack | `82d07de3b84ed4428f6a302b70f4b555148dfeb0` | 90988 | 95/95 | 11/12 (missing ẞ) | 4/69 | no | liga, locl, salt |
| bungee | `59dfddc539f9ebbaf5134c7b272970d88aba0ba9` | 118996 | 95/95 | 12/12 | 4/69 | yes | liga, locl, salt, vert |
| syncopate | `a1fbf3f34a8359953432674c7805fba452358fc2` | 174132 | 95/95 | 11/12 (missing ẞ) | 1/69 | no | — |
| playfairdisplay | `7a09eb71f10622fd083134ac9ed46f59b21bee18` | 300724 | 95/95 | 12/12 | 4/69 | no | calt, dlig, liga, locl |
| cinzel | `d218a0b9c8879fd5a708872cc0ef357e507b35ca` | 125468 | 95/95 | 11/12 (missing ẞ) | 4/69 | no | calt, dlig, locl |
| instrumentserif | `36fac00ef9b7d523236df6536cb09c712bb2c7e4` | 70012 | 95/95 | 12/12 | 0/69 | no | dlig, liga, locl |
| abrilfatface | `e761f7b9c3c77290511fd87c296c8a3077d5db44` | 67364 | 95/95 | 11/12 (missing ẞ) | 4/69 | no | calt, dlig, liga, locl |

All tested binaries map 95/95 ASCII. Several omit uppercase sharp S; no tested font is comprehensive Greek. Prior W2 Anton and Alfa Slab One witnesses found 212/212 Western Latin, 4/69 and 1/69 Greek respectively; new tests here deliberately limited (different exact files/witnesses if re-pinned). Sedgwick Ave, UnifrakturMaguntia, UnifrakturCook, Grenze Gotisch, Bungee, Playfair Display and Instrument Serif tested 12/12 German. Bungee has vertical metrics and a vert substitution feature in the tested binary; validate real vertical layout, upright forms, kerning, direction, orientation and export instead of manually rotating text as a substitute. Its optional layers and color-font formats are not runtime-approved. Maguntia includes hlig and liga; do not enable all historical ligatures globally. Rubik Spray Paint is ~0.94 MB for one regular binary; budget and profile expensive outlines and export. Compare actual font binary, outlines, size, kerning, bounds and rendering in common specimen strings across macOS/Linux/platform renderers. No direct visual specimen rendering of all proposed faces yet.

## 7. Font Squirrel and Adobe triangulation

Archive taxonomy identifies blackletter and display classes, while graffiti, poster and many design idioms appear as overlapping tags. Live [graffiti tag](https://www.fontsquirrel.com/fonts/list/tag/graffiti) and [poster tag](https://www.fontsquirrel.com/fonts/list/tag/poster) aided discovery (e.g. HVD Poster, Nosifer Caps, Octin Spraypaint, Barrio, Gravitas One, Ostrich Sans Inline, Steelfish); category-page/repeated retrieval was incomplete in the research interface. Do not infer exclusion from retrieval failures. Font Squirrel's list is discovery, not rights evidence. Adobe also offers listings of several overlapping faces; the upstream license-bearing files, as above, govern selection. No commercial Adobe-only license or assumption that free commercial use means redistributable.

**Next:** B05 stencil, ornamental, retro. Keep all previously chosen classifications and pending grunge.typewriter Special Elite. Subsequent B06 grunge, techno and effects (Rubik Filtered, Monoton as comparisons); B07 math, emoji and language. Distinct superfamily pairings and role pairings after shortlist; no runtime binding, binary additions, source-lock or CI changes in this decision.
