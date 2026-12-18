# Typography catalog review — B07 emoji supplement

**Date:** 2026-12-18  
**State:** targeted follow-up; design proposal, not resource/runtime admission.  
**Prior:** [B07](Typography-Catalog-Review-B07.md). OpenMoji Color remains default; Fluent is the three-dimensional-looking opt-in style. No Noto or JoyPixels admission.

## Android and Roboto

Roboto is not an emoji superfamily member. AOSP documents the separate `NotoColorEmoji.ttf` and OEM fallback options: [Android custom font fallback](https://source.android.com/docs/core/fonts/custom-font-fallback). The [Noto Emoji project](https://github.com/googlefonts/noto-emoji) publishes fonts under OFL 1.1. Google also documents [Noto 3D Emoji on Android 17](https://support.google.com/android/answer/18200796), a high-resolution bitmap style; the exact new 3D redistribution binary/license was not separately verified. Noto remains excluded by aesthetic decision; Fluent already provides a dimensional style.

## Proposed third identity — Twemoji

`emoji.twemoji`: clean flat full-color vector pictograms, usually without the characteristic heavy external outlines of OpenMoji or the dimensional shading of Fluent. A meaningful third style in a three-choice emoji design catalog, rather than a duplicate first-choice family.

- [Upstream jdecked/twemoji](https://github.com/jdecked/twemoji) latest release verified as v17.0.3. Upstream declares support for Emoji 17.0. Artwork: CC BY 4.0; code: MIT. Distributing derived fonts must preserve relevant artwork attribution/license, notices and change indications; MIT code license does not replace graphics license.
- [TCOTC/twemoji-colr v17.0.3](https://github.com/TCOTC/twemoji-colr/releases/tag/v17.0.3): independent build with a documented nanoemoji COLRv1 and GSUB pipeline; release assets TTF 1,477,308 bytes, WOFF2 648,932 bytes. 
- [iebb/emojifonts 2026.12](https://github.com/iebb/emojifonts/releases/tag/2026.12): community alternatives, `twemoji-colrv0.ttf` 1,808,116 bytes, `twemoji-svginot.ttf` 9,974,684 bytes and `twemoji.ttf` 28,709,860 bytes (sbix variant as described by project). One semantic identity across formats, not three separate choices.
- [Mozilla twemoji-colr](https://github.com/mozilla/twemoji-colr): established COLR/CPAL build precedent; verify current repertoire if considered.

Upstream declarations and release file metadata inspected, not font binary contents, typography/sequence coverage or rendering. Exact chosen artifact, attribution chain, cmap + ZWJ/modifier/flag/keycap sequences, color format support on native and export platforms and explicit fallback must be qualified before admission. Do not equate release tags with actual complete coverage.

## Other scan findings

| Family | Status and reason |
|---|---|
| Tossface | Korean minimalist color emoji; upstream [repository](https://github.com/toss/tossface) declares Unicode 14.0; [bespoke Korean license](https://github.com/toss/tossface/blob/main/LICENSE) permits bundling/redistributing the original with required notices, but limits unauthorized modified editions. Not standard OFL/MIT; reserve pending exact official terms and modification rights; older coverage. |
| Adobe EmojiOne Color | [Original repo](https://github.com/adobe-fonts/emojione-color), Adobe MIT license and EmojiOne 2.3 artwork provenance (old CC BY 4.0 artwork; preserve provenance/credit). OpenType-SVG true font, Unicode 9.0. Historical curiosity only. |
| EmojiTwo | [Open fork](https://github.com/EmojiTwo/emojitwo) of legacy EmojiOne artwork, CC BY 4.0; older repertoire (font build gaps) as noted B07. Not a current comprehensive default. |
| Blobmoji | [Noto-derived retro blob emoji](https://github.com/C1710/blobmoji) project archived 2026-06-04; final release v15.0 reported by API, OFL font. Reserve only; neither current nor distinct enough to override existing Noto exclusion. |
| Mutant Standard | [FAQ](https://mutant.tech/about/faq) explicitly states CC BY-NC-SA design license; noncommercial restrictions incompatible with distribution policy. |
| JoyPixels | Current commercial font licensing; exclusion unchanged. |

## Proposed disposition

Three distinct visual styles: `emoji` / `emoji.default` = OpenMoji Color; `emoji.fluent` = Fluent Emoji Color; `emoji.twemoji` = Twemoji. The new family is a proposal superseding B07's earlier decision to leave Twemoji as comparison only. If accepted together with the B07 proposal, the count becomes 142 design candidates over 21 classes (or 143 with optional New Computer Modern Math); the existing accepted count is unchanged pending the review. No Noto, no additional primary category, no resource changes.



**Follow-up (2026-12-18):** the [Emoji confirmation](Typography-Catalog-Review-B07-Emoji-Confirmation.md) verifies the original OpenMoji Color choice and supersedes the blanket exclusion for Google's **Noto 3D Emoji only** as a proposed fourth identity. Original three-choice recommendation remains the historical checkpoint. No resource admission.
