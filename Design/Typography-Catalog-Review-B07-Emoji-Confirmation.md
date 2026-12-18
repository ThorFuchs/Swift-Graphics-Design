# Typography catalog review — B07 emoji confirmation / Noto 3D

**Date:** 2026-12-18  
**State:** user preference recovered, new design candidate proposal; resource/runtime HOLD.

## Recover the original baseline

- Original user choice on 2026-12-16: OpenMoji Color was explicitly selected with an aesthetic comparison to Apple's emojis; the user requested a dedicated font/format spike. Noto Color Emoji had been compared earlier but was superseded by this choice.
- [Swift-Graphics-Design-Semantic-Font-Catalog.json](https://chatgpt.com/library?file_id=libfile_fde3_f-9599a3a4e4fc8191bc0d2904e47201fa_98402da349888191b3824dc951cde083&account_id=personal), lines 719–731 and 739: `emoji.color` = OpenMoji Color, family ID openmoji-color, baseline-discussion; bare emoji maps to emoji.color.
- [OpenMoji-Color-Reference-Atlas.pdf](https://chatgpt.com/library?file_id=libfile_fde3_f-5dc9396801148191b5c356197deeb4bf_98402da349888191b3824dc951cde083&account_id=personal), page 1: OpenMoji Color reference atlas, CC BY-SA 4.0, 88-page document, 4,572 catalogue entries.
- The existing [R1 taxonomy](Typography-Taxonomy-R1.md) and [B07](Typography-Catalog-Review-B07.md) agree on OpenMoji Color. No evidence of a replacement with an Apple system font or another iOS-like face. Keep semantic style preference separate from ownership and actual metrics.

## Narrow exception: Noto 3D Emoji

User now expresses preference for the separate 3D emoji artwork. It is not a request to add the Noto text superfamily or the former 2D Android emoji set. Proposed semantic selector: `emoji.noto-3d`.

Verified official upstream [googlefonts/noto-emoji release v2026-09-24-unicode18_0](https://github.com/googlefonts/noto-emoji/releases/tag/v2026-09-24-unicode18_0), published 2026-09-24. Release declares 3D version **3.054** (2D 2.057), and release tag names Unicode 18.0. [Exact 3D/fonts/LICENSE at tag](https://github.com/googlefonts/noto-emoji/blob/v2026-09-24-unicode18_0/3D/fonts/LICENSE) declares SIL Open Font License 1.1; blob d952d62c065f3f35fb83a173496e90b21525aef3. Original font bundling and redistribution are permitted under OFL conditions; retain license/notice and comply with reserved-name and derivative requirements. A font's availability does not imply identical rendering across platforms.

Official `Noto-3D-Emoji-Fonts.zip`: **820,786,946 bytes**, published digest `sha256:ff931ea940003559f25a63472092b0f5038b36ff2352c3c2e77649ee4aa599bf`. The following exact Git LFS pointer metadata was retrieved at the release tag; these are payload sizes and OIDs, **not locally downloaded or rehashed font bytes**.

| Font artifact | Payload bytes | LFS SHA-256 OID |
|---|---:|---|
| `Noto-3D-128.ttf` | 147,882,884 | `6f4312a7c02d0c9de88095ee65e320ffe9316d2d8d56e4c515e7181fca5ed439` |
| `Noto-3D-192.ttf` | 228,959,280 | `278e14dfc2c7f528f42a7e7d34eb1e302250d6b400e0fceb07a4ad2da72b617a` |
| `Noto-3D-watch.ttf` | 35,598,452 | `d5934469c144a951d26be9ae7173a702a6231418e18bfb395fbda3683891838c` |
| `Noto-3D-128-noflags.ttf` | 140,952,312 | `0fdfec3dbefb214750465b5c17ac8f7c47286fc0c88d8605c12cd45e86613f7c` |

Other variants include 192 and watch without flags, and flag-only files for each of the three sizes. Do not bundle the archive or multiple full fonts by default. Select an appropriate bitmap resolution and optional resource package after native Color font format and export tests; the user can choose the 3D aesthetic independently. Watch may be a size-efficient candidate but visual fidelity and completeness must be measured, not presumed.

[Android Help](https://support.google.com/android/answer/18200796?hl=en) describes the 3D design as a high-resolution bitmap font on Android 17. Distinguish it from Microsoft Fluent's gradient-based vector Color artwork and separate rendered raster 3D asset set. We did not independently parse the Noto 3D color table, validate actual Unicode 18/RGI support, assess runtime/export color support, or download the large release archive. Qualification must pin the precise chosen binary and verify legal notices, sha256, sequence shaping, color tables, visual quality at actual sizes, CoreText/SwiftUI and portable output. Do not silently use the Apple/Android system font.

## Proposed four families

| Selector | Identity | Design intent |
|---|---|---|
| `emoji` / `emoji.default` | OpenMoji Color | Confirmed original default; outlined illustration |
| `emoji.twemoji` | Twemoji | Flat color pictograms (proposal from prior supplement) |
| `emoji.fluent` | Fluent Emoji Color | Vector gradients / dimensional Microsoft design (proposal) |
| `emoji.noto-3d` | Noto 3D Emoji | Richly rendered bitmap art (new user-supported proposal, qualification HOLD) |

Four distinct visual identities; variants/encodings within each are implementation representations, not new families. If the full B07 proposal is accepted this yields 143 design candidates across 21 classes, 144 with optional New Computer Modern Math. The prior 132 accepted count remains unchanged until B07 is finalized. No top-level category change. No binaries added.
