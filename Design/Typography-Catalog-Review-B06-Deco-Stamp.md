# Typography catalog review — Deco Stamp rights clearance

**Date:** 2026-12-18  
**State:** EXCLUDED — user decision, 2026-12-18. Deco Stamp is removed from candidate admission consideration because permissive redistribution rights could not be established. User-supplied TTF and accompanying info.txt were inspected; restricted embedding independently confirmed. Retain the research as evidence only, and postage-style lettering as an open design intent, not an active selector. No font binary or runtime binding was added.  
**Related:** [Seal spike](Typography-Catalog-Review-B06-Seal-Spike.md).

## Candidate

- Family: Deco Stamp, Regular; Claude M. Derieppe (Chloe).
- Proposed semantic selector: `effects.postage`. Individual pictorial initials enclosed in a postage-stamp-like motif, independent of the Postmark/Seal/Stamp composition roles. No new primary class; no claim that this selector is implemented.
- Verified in the supplied TTF: font version Macromedia Fontographer 4.1 12/11/99, PostScript name DecoStamp. The head.created and head.modified timestamps both decode to 1999-11-12 12:03:26 UTC.
- [Klingspor Museum type designer specimen book](https://www.klingspor-museum.de/KlingsporKuenstler/Schriftdesigner/DERIEPPE/CMDerieppe.pdf), page 6, independently documents the exact family, author and Freefont designation with alphabet specimens. This is strong historical corroboration, not an affirmative grant of redistribution, app embedding or modification rights.
- [FontToolbox](https://www.fonttoolbox.com/fonts/deco-stamp) reports 60 glyphs/53 encoded characters, ASCII, and a technically restricted embedding flag based on its copy of the binary. The supplied binary independently confirms these technical facts; see direct evidence below. The original author grant remains unverified. The intended scope would be decorative alphabet/initials only; missing characters would require explicit resolution, not silent recasing or substitutions.

## Evidence and blockers

| Source | Evidence | Limitation |
|---|---|---|
| [FontToolbox](https://www.fonttoolbox.com/fonts/deco-stamp) | Freeware; commercial rights unspecified. Reports included info.txt advertising free fonts, without explicit permissive license. | Prior live retrieval failed. The user subsequently supplied both files; direct read-only inspection independently corroborates the info.txt and fsType claims. |
| [Acefont](https://www.acefont.com/font/deco-stamp) | Freeware; claims free commercial and personal use. | Distributor copy and interpretation, not author-specific grant. |
| [All Free Fonts](https://www.allfreefonts.com/font/Deco-Stamp) | Freeware; claims free commercial and personal use. | Distributor claim. |
| [WhatFontIs](https://www.whatfontis.com/FF_Deco-Stamp.font), [Font2s](https://font2s.com/fonts/4607/deco_stamp.html) | Personal use only. | Conflicting distributor labels. |
| [Luc Devroye's type design index](https://luc.devroye.org/fonts-25736.html) | Documents DecoStamp among the designer's free creations, public professional links to DaFont and FontSpace. | No exact license or app rights. |
| [DaFont author page (Chloe5972)](https://www.dafont.com/claude.d64) | Author profile provides a private-message contact route and historic official site. Many other fonts are marked 100% Free. | Deco Stamp not found in the author's listed 43 fonts; terms for other works do not extend to it. No communication sent. |
| [FontSpace Beeline](https://www.fontspace.com/beeline) | Identifies Claude Derieppe, mixed licensing labels across families. | No exact Deco Stamp source found. |

Legacy author URLs multimania.com/clo and clofont.free.fr/Police.htm, plus an archive retrieval attempt, were not retrievable in this research. No independent professional response or author-hosted archive obtained; a user-downloaded copy and its accompanying info.txt are now available for examination. An author-level license grant is still the gating evidence. Free download, museum Freefont designation, and permission for rendered artwork alone are insufficient for a distributable font package. Do not edit restricted-embedding bits to circumvent an unknown license; if the author clarifies permissions, qualify technical flags and use an authorized corrected package where necessary.

## Direct evidence from user-supplied files (2026-12-18)

The user downloaded Deco Stamp.ttf together with info.txt and supplied both. Read-only inspection used fontTools TTFont and SHA-256; no font was installed, modified, uploaded to the repository, or distributed. The fingerprints identify the exact inspected copies, not a separately authenticated author-side release.

| File | Bytes | SHA-256 |
|---|---:|---|
| Deco Stamp.ttf | 159704 | df3c3cd43ed8045668040b779fecbaadb27c4447c27a5d337ac06ea9450b167c |
| info.txt | 56 | 27a32315cfa0cf4bd4f9cdac834d98e9b1a487b1ce9bfd5253912b1b0f991151 |

The complete info.txt has two ASCII lines, CRLF between them, a trailing space on line one and no final newline. Its text advertises additional free fonts at the old designer URL; it supplies no express license grant.

```text
More Free Crazy Fonts at
http://www.multimania.com/clo
```

TTF inspection:

- Name IDs 0–7 in Unicode, Macintosh and Windows naming records: copyright attribution to Melle DERIEPPE Claude and the old website; family Deco Stamp; subfamily Regular; unique identifier Macromedia Fontographer 4.1 Deco Stamp; full name Deco Stamp; version Macromedia Fontographer 4.1 12/11/99; PostScript DecoStamp; blank trademark entry. No name ID 13 (License Description) or 14 (License Info URL), nor an explicit grant in any retrieved name record.
- OS/2 version 1, fsType decimal 2 (hex 0x0002), **Restricted License embedding**, independently confirmed. The [OpenType specification](https://learn.microsoft.com/en-gb/typography/opentype/spec/os2#fstype) specifies explicit owner permission for modification, embedding or exchange under this setting. The technical flag does not by itself adjudicate the actual legal license; it could reflect an old export setting, but no affirmative rights document establishes that here. Do not clear the bit or otherwise work around it. [Naming table specification](https://learn.microsoft.com/en-us/typography/opentype/spec/name) defines IDs 13 and 14; their absence alone would not prove prohibition, but it does not supply a grant.
- maxp.numGlyphs = 60; best cmap contains 53 code points, exactly U+0020, U+0041–005A, U+0061–007A. Numbers, punctuation, accented letters, eszett and euro absent. Suitable only for explicitly limited alphabetic ornamental usage if later cleared. No GSUB/GPOS tables. No synthetic change proposed.

The evidence originally justified RIGHTS HOLD; the user subsequently elected to EXCLUDE Deco Stamp instead of pursuing clearance. Free availability is not evidence sufficient for our redistribution/embedding/modification requirements; neither the note nor the binary establishes a permissive license. An explicit rights grant or authorized OFL release would be necessary before any separate future reconsideration. No current outreach or clearance work is requested. The [OFL FAQ](https://openfontlicense.org/ofl-faq/) explains the bundling rights we seek; that license does not apply absent an actual grant. No attempt to contact the author made, no font resource or runtime admission.

## Historical clearance option (not pursued)

Public professional [DaFont profile](https://www.dafont.com/claude.d64) offers a private-message entry. The account is historically associated with the designer; present responsiveness unverified. Ask for explicit written permission or an OFL-1.1 release covering the exact font, commercial/noncommercial usage, redistribution with software (source repo / package / apps), embedding/export, and modifications/subsets if needed. If granted, retain the actual grant and exact upstream font/licensing files, verify cmap/embedding flags, attribution, source hashes and renderer behavior. No third-party communication initiated.

Suggested French message (draft only):

> Bonjour,  
> Nous avons découvert votre magnifique police Deco Stamp et aimerions l'intégrer à notre catalogue typographique open source Swift Graphics Design. Seriez-vous d'accord pour la publier sous la SIL Open Font License 1.1, ou nous accorder par écrit l'autorisation de l'utiliser, de la redistribuer avec nos bibliothèques et applications (y compris commerciales), de l'incorporer dans les documents exportés et, si nécessaire, d'en adapter les fichiers pour la compatibilité technique ? Nous conserverions bien entendu votre nom, la mention de copyright et les conditions de licence. Merci beaucoup pour votre travail et pour votre réponse !

## Fallback: original composition

If permission is not obtainable, preserve the design intent using a new, independently designed postage label treatment with original perforated border geometry, editorial spacing/ornamentation and an already approved open font, for example a qualified serif. Do not trace Deco Stamp glyphs or copy its distinctive artwork. Prefer the existing future Postage Label/Seal composition work so arbitrary text and locale support remain intact. If later a truly intrinsic original font is warranted, ensure source-license terms and new naming/attribution for any modified OFL font. Do not produce or distribute a font until separately authorized and qualified.

## Decision

**User decision: exclude Deco Stamp from our catalog, including its candidate shortlist and distribution.** Keep `effects.postage` only as an unbound design/backlog idea; a future independently qualified permissively licensed font or original composition can fulfill it. No further author-contact work is planned. Retain this dossier solely as historical qualification evidence. No resource/selector/count change; Deco Stamp was never admitted. The other pending Effects proposals and the 21 primary categories are unchanged.
