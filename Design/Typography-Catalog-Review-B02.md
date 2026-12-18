# Typography catalog review — B02: Mono, Condensed

**Date:** 2026-12-18
**Status:** DESIGN SHORTLIST ACCEPTED (user review, 2026-12-18) — no runtime/resource admission; provisional/conditional qualifications unchanged.
**Related:** [R1 taxonomy](Typography-Taxonomy-R1.md) · [B01 review](Typography-Catalog-Review-B01.md) · [Superfamily discovery](Typography-Superfamilies-Discovery-W3.md).

## 1. Product decision

B01's 27-family design shortlist was endorsed by the user. The catalog is deliberately curated rather than minimal or exhaustive: aim for roughly 70 purposeful families (prefer below 100; no hard per-category quota). The objective is high practical coverage and repeatable, semantically chosen typography; it is not an empirically measured 99% coverage claim. Identical semantic requests resolve to identical pinned family IDs/versions under the same catalog/profile, unless the caller explicitly requests a different family or context. Count distinct selected families, not styles/feature variants/default aliases. Allow exact external family selection only through a separately designed explicit mechanism, outside the semantic catalog.

Pairings are a separately deferred work item (after B01–B07): a curated, evidence-backed pairing registry, including heading/body, labels/data, code/explanation, math/text and editorial accents; distinguish matching superfamily members from intentional cross-family contrast. Evaluate optical scales, x-height, stroke/weight balance, spacing, baseline, numerals and intended use in real visual specimens. Prefer named reproducible combinations, not a random font suggestion or a forced complete cross-product. Pairings do not change the R1 top-level vocabulary.

## 2. Mono — 11 proposed families

| Selector | Family | Disposition and distinct purpose |
|---|---|---|
| mono.default | Cascadia Mono | Baseline; neutral modern fixed-width UI/terminal; no programming ligatures; R1 default candidate |
| mono.plex | IBM Plex Mono | Baseline; group member; technical typography with matching Plex text |
| mono.source | Source Code Pro | Baseline; group member; coordinated with Source Sans and designed for coding/UI |
| mono.libertinus | Libertinus Mono | Group member; serif-derived mono in book/academic contexts; a single regular typeface, not a full imagined set |
| mono.roboto | Roboto Mono | Group member; modern neutral mono for coordinated Roboto usage |
| mono.programming | JetBrains Mono | New; purpose-designed code reading, deliberate character differentiation, programming features |
| mono.operators | Fira Code | Baseline; particularly rich operator-ligature and console repertoire; operator typography in code presentations, not a universal ligature switch |
| mono.compact | Iosevka Fixed (normal width) | New; narrow half-em cell, fixed/no-ligation terminal family; select exactly one coherent build, no custom variant proliferation |
| mono.accessible | Atkinson Hyperlegible Mono | New; low-vision-friendly character differentiation, table and programming applications, sibling of B01 Atkinson Next |
| mono.typewriter | Courier Prime | Baseline; classical true monospaced typewriter / screenplay, four style files |
| mono.literary | Compagnon (Roman first) | W2; historical mechanical typewriter character; Roman ASCII fixed advance verified below, full proposed admission conditional on broader spacing/style/coverage tests |

Source: [Cascadia](https://github.com/microsoft/cascadia-code), [IBM Plex](https://github.com/IBM/plex), [Source Code Pro](https://github.com/adobe-fonts/source-code-pro), [Libertinus](https://github.com/alerque/libertinus), [Roboto Mono](https://fonts.google.com/specimen/Roboto+Mono), [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono), [Fira Code](https://github.com/tonsky/FiraCode), [Iosevka](https://typeof.net/Iosevka/), [Braille Institute Atkinson Mono](https://www.brailleinstitute.org/freefont/), [Courier Prime](https://github.com/quoteunquoteapps/CourierPrime), [Compagnon foundry repository](https://gitlab.com/velvetyne/compagnon).

**Programming policy:** programming is a true semantic selection intent within mono, not a top-level class. Keep exact source characters and source-range mappings. Ligatures are explicit OpenType rendering options independent of the family selector: disabled by default for exact grids, terminals, machine-readable source specimens and identifiers; enable only with verified cluster/cell advances, text extraction and caret/selection behavior where appropriate. Cascadia Code is a sibling variant of Cascadia Mono, not a second catalog entry; JetBrains Mono NL likewise available when needed; no Nerd Font variants in the semantic catalog. Iosevka's quasi-proportional variants are excluded from mono. For every admitted face/preset measure actual advances (combining marks/zero-width sequences separately), verify tabularity across digits, grid-compatible shaping, and exact width across style changes where needed.

**Additional comparisons:** Monaspace (especially Neon; ink/texture healing and five matching styles are interesting; compare on fixed-grid semantics rather than importing another group), Hack, Inconsolata, Anonymous Pro, League Mono, DM Mono, Liberation Mono (for Courier New metric compatibility), Latin Modern Mono and Fira Mono. No obligatory extra family or fifth group. Font Squirrel [programming](https://www.fontsquirrel.com/fonts/list/tag/programming), [monospaced](https://www.fontsquirrel.com/fonts/list/tag/monospaced), [typewriter](https://www.fontsquirrel.com/fonts/list/tag/typewriter) tags were retrievable; the equivalent standalone classification pages were not. The archived user-provided Font Squirrel PDF independently confirms all three classifications. Their tags cross semantic/metric boundaries; this project's actual advance requirement is stronger.

### 2.1 Direct binary witness — resolve old typewriter ambiguity

- **Special Elite**: retrieved Google's original [SpecialElite-Regular.ttf](https://github.com/google/fonts/blob/main/apache/specialelite/SpecialElite-Regular.ttf) via GitHub contents API (blob 6654876f95f11cb2b55c7c4254727ef68dbea74c). Parsed sfnt cmap format 4, hhea/hmtx, head and post. 95 ASCII spacing characters had 87 distinct advances, 402..1429 design units, 2048 UPM; post.isFixedPitch = 0. Space 600, i 1164, W 1318, M 1429, 0 1251, 1 1167. It is not a true mono: transfer former mono.typewriter-distressed to **grunge.typewriter** for B06 (user decision, 2026-12-18). The worn ink ribbon and deliberately imperfect letterforms are the primary selection intent; historical/typewriter aesthetics remain orthogonal tags. No duplicate retro or mono entry.
- **Compagnon Roman**: recovered a public [mirror](https://github.com/Dragos-F/Godot---Behind-the-Hydras-Eyes/blob/e12aa3eac6ac7c238ca4d7b4d81b68c24d06eace/behind-the-hydras-eyes/Visual%20Assets/compagnon-master/compagnon-master/fonts/Compagnon-Roman.otf) of the W2 Font Squirrel witness. Byte-identical to retained W2 record: SHA-256 0750c9f473e03177e5ad966fd2d0de84e21ea9b6086dbd432d43e63566f7131e, 54,376 bytes; blob e79cc361ae793954fd247308ee3819f2c662e2d2. FontTools hmtx/cmap inspection: all 95 printable ASCII characters including space have exactly 600 advance units, 1000 UPM; post.isFixedPitch = 0. The flag alone is insufficient. W2 Roman had 198/212 Western Latin and 3/69 modern Greek probe coverage, so potentially a restricted decorative/historical mono, not generic fallback; the family has differently designed styles, not interchangeable weights. Qualify authoritative foundry artifacts and all actually enabled styles/code points; no implicit non-mono fallback.

The existing 7 legacy mono entries are all accounted for: Cascadia, Plex, Courier Prime, Source Code Pro, Fira Code, Compagnon (conditional) retained under new selectors; Special Elite moved to B06 (grunge). Preserve historical witnesses and old keys, but no executable alias migrations yet.

## 3. Condensed — 7 proposed families

| Selector | Family | Disposition and distinct purpose |
|---|---|---|
| condensed.roboto | Roboto Condensed | Baseline, group member; neutral everyday diagrams/labels/eyebrows; R1 provisional default |
| condensed.plex | IBM Plex Sans Condensed | Baseline, group member; technical graphics and coordinated Plex contexts |
| condensed.humanist | Fira Sans Condensed | W2; humanist narrow typography for reading/UI |
| condensed.editorial | Oswald | W2; Alternate Gothic-inspired narrow headings/section titles, supports case distinction |
| condensed.signage | Barlow Condensed | New; softer slightly rounded transport/public-signage idiom; broad weight and italic system |
| condensed.industrial | D-DIN Condensed | New; DIN-derived engineering/transport instrumentation, technical signage; conditional on authoritative exact font/license/coverage qualification |
| condensed.serif | Libre Caslon Condensed | New; deliberately redrawn compact Caslon-derived serif for narrow editorial titles and text; qualification required |

Bare condensed and condensed.default will alias condensed.roboto after qualification; no duplicate family. Select designs for compactness rather than arbitrarily scale the horizontal axis; a designed width axis is a separate capability of another family, not a reason to duplicate it in condensed. D-DIN source/license provenance: the Font Squirrel condensed tag lists D-DIN; [Fedora package](https://packages.fedoraproject.org/pkgs/d-din-fonts/d-din-condensed-fonts/index.html) identifies the original Datto/Monotype design; [OFL notice](https://github.com/alo-exp/design-system/blob/main/kit/fonts/D-DIN-OFL.txt) is mirrored and names D-DIN Condensed, but package/source files and mixed documentation licensing need exact verification. No other DIN proprietary font is implied.

Sources: [Font Squirrel condensed tag](https://www.fontsquirrel.com/fonts/list/tag/condensed), [Fira Sans Condensed release](https://github.com/mozilla/Fira/releases), [Oswald](https://github.com/googlefonts/OswaldFont), [Barlow](https://github.com/jpt/barlow), [Libre Caslon Condensed original](https://github.com/ertekinno/libre-caslon-condensed) and [OFL](https://github.com/ertekinno/libre-caslon-condensed/blob/main/OFL.txt). Its author created a separate design in response to a lack of open condensed serifs; Google Fonts [onboarding issue](https://github.com/google/fonts/issues/6603) accepted it. This is a deliberate compact serif, not compressed output from Libre Caslon Text.

**Legacy triage:** retain Roboto Condensed, Plex Sans Condensed, Fira Sans Condensed, Oswald. Bebas Neue is explicitly designed as a display family (open-source v2 uppercase design; lowercase Pro proprietary): move to B04 display comparison, no double classification. Open Sans Condensed W2 witness was Open Sans / Condensed Light v1.10 (local reference only; not proven current separate family); reserve rather than claim modern resource identity. The six old condensed entries are all accounted for. League Gothic (also Alternate Gothic-derived; compare against Oswald), Antonio, Big Shoulders, Economica, Fjalla One, Archivo Narrow, Fira Sans Compressed, Barlow Semi Condensed and Instrument Serif are comparison reserves; primary intended use and actual width/legibility determine admission. No forced saturation.

### 3.1 Preliminary compactness witness

Local installed reference fonts (not pinned upstream release candidates). FontTools raw hmtx advance sum, no kerning/shaping, text "Quarterly revenue | 2026 Q4 | 1,234.56", regular; all measured at equal em or normalized to OS/2 x-height. Not a complete specimen or a quality threshold:

| Family | Width in em | Width in x-height units |
|---|---:|---:|
| IBM Plex Sans | 17.75 | 34.41 |
| Roboto | 16.86 | 31.91 |
| Barlow Condensed | 12.50 | 24.70 |
| Oswald | 14.25 | 24.66 |

The two condensed witnesses are substantially narrower for this sample, including after x-height normalization. Do not rank all proposed families from this single comparison; measure multiple Western Latin/Greek labels with shaping, legibility, numerals and styles at common visual size.

## 4. Outcome and next block

B02's accepted design shortlist contains 18 distinct family identities (11 mono incl. conditional Compagnon, 7 condensed incl. conditional D-DIN). B01 + B02 = 45 shortlist identities, excluding reserved, transferred and default-alias entries. The overall target is a guiding range, not a quota. No production font install, source-lock update, default binding, license certification or runtime code change. Exact upstream licenses, versions/hashes, glyph coverage, font feature behavior and visual specimens remain qualification gates. B03 will examine everyday handwriting, calligraphic script and comic lettering, retaining prior candidates and comparing purpose-designed comic lettering. Pairings follow catalog closure.
