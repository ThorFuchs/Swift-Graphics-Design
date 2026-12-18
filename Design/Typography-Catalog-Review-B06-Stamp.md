# Typography catalog review — B06 follow-up: Stamp

**Date:** 2026-12-18
**Status:** ACCEPTED USER DECISION (2026-12-18). B06 (including Tuscan) is accepted; no new candidate or category admitted by this follow-up.
**Related:** [R1 taxonomy](Typography-Taxonomy-R1.md) · [B06 accepted catalog](Typography-Catalog-Review-B06.md).

## 1. Inventory correction and recommendation

R1 initially contained 20 primary categories and B06 acceptance adds Tuscan, yielding 21. Stamp has never been a top-level ID in that frozen inventory; the accepted selector is **grunge.stamp** (Frijole, OFL-1.1). Stencil is a different existing top-level category: its defining visual construction is the interruptions/bridges of a cutout stencil; a physical stamp is a relief/contact printing process that can use ordinary uninterrupted type and may leave an uneven impression. No implied physical manufacturing guarantee from either font class.

Accepted: **no additional Stamp primary category**. A stamp is primarily a printing process, visual intent or composition role, rather than a coherent anatomical family like Tuscan. The user explicitly accepted this recommendation and the treatment of Postmark and Seal as future graphic composition roles. Existing grunge.stamp remains accepted design-side, with an orthogonal stamp tag for discovery.

## 2. External triangulation

| Comparison | Distinguishing style | Admission status |
|---|---|---|
| [Frijole](https://github.com/google/fonts/tree/main/ofl/frijole) | Thick slab-serif with rough, double/irregular inked edges; stamp-like | Already accepted grunge.stamp, exact OFL and binary inspected B06; visual intent, not claimed actual stamp-derived |
| [Rubik Distressed](https://github.com/google/fonts/tree/main/ofl/rubikdistressed) | Bold, irregularly worn sans ink body | Already accepted grunge.distressed; useful stamp-like tag, no duplicate |
| [ITC Rubber Stamp](https://www.myfonts.com/de/collections/rubber-stamp-font-itc/) | Alan Birch (1983), corroded uppercase stencil/stamp effect | Commercial comparison, no open redistribution evidence |
| [Mailart Rubberstamp](https://www.k-type.com/fonts/mailart-rubberstamp/) and [Sans](https://www.k-type.com/fonts/mailart-rubberstamp-sans/) | Actual individually stamped mail-art lettering interpreted with Clarendon Condensed / sans skeleton | Foundry offers free personal-use styles and commercial licenses; not open bundle candidates |
| [Chinese Rocks](https://typodermicfonts.com/between-the-lines/stories/chinese-rocks/) | Polygonal rough hand-cut lettering reconstructed from export-crate stamp impressions | Foundry notes Regular free commercial use, other styles commercial; exact redistribution/app rights unverified, comparison only |

The [English Stamp Company font guide](https://www.englishstamp.com/select-your-font/) recommends ordinary regular serif, sans serif and typewriter faces for text-heavy stamps, demonstrating that physical stamp use does not define a font class. The [Smithsonian National Postal Museum postmark overview](https://postalmuseum.si.edu/exhibition/hunting-for-wiesenthals/collecting-postmarks) describes town/date and circular date mark conventions: a postmark is typically structured information plus a circular composition, not a designated letter anatomy. The [Liechtenstein Postal Museum](https://stamps.postmuseum.li/knowledge) illustrates different postage-stamp printing processes; postage stamp design is likewise not equivalent to rubber stamp lettering. Font Squirrel direct stamp/rubber-stamp/letterpress tag URLs could not be retrieved; no claim that the site does not have appropriate tags or fonts. B06's accessible grunge tag evidence is already recorded.

No evidence of three sufficiently distinct primary letterform models whose defining feature cannot be covered by current classes. In contrast, Tuscan has characteristic branched/mannered terminals and active contours across four distinct accepted open font candidates. No extra font suggested for admission merely to support a new class. The separate [enclosed lettering / seal spike](Typography-Catalog-Review-B06-Seal-Spike.md) considers intrinsic enclosure effects under the existing Effects class, not Stamp.

## 3. Application of the classification

- Distressed impression, incomplete transfer, weathering: **grunge.stamp** (Frijole) or grunge.distressed (Rubik Distressed); preserve their existing primary identities.
- Clean administrative address/name/date stamps: ordinary sans/serif/mono, often regular weights; recommended selection by functional legibility, not a different font class.
- Actual interrupted stencil forms: **stencil**, not automatically stamp.
- Postal date marks, circular seals, boxed wordmarks, validation labels and wax/embossed motifs: **graphic composition roles**, constructed from text paths, circles, borders, alignment, spacing, and optional ink/texture/embossed paint. Example applications to Swift Composition/Temporal Graphics: stamp/label presets using arbitrary qualified existing font selectors. Postmark and Seal are accepted future composition roles; this remains a design decision, not a new schema/API or implementation. No suggestion to impersonate real official marks; synthetic illustrative badges and user-specified legitimate designs only.
- Ink distress as a renderer treatment vs distress baked into font: keep as separable choices, not duplicate effects or default double distress.
- For actual physical stamping, qualify minimum stroke width, negative gaps, material, scale and orientation; visual style alone is insufficient.

The current accepted B06 shortlist stays 132 families across 18 of 21 classes; no migration or resource change is required. Next B07: math, emoji, language.
