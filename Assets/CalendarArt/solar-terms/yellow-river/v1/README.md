# The Twenty-Four Seasons — Yellow River Seasons / 二十四節氣

24 independently generated solar-term header artworks, 12 derived Gregorian
month header artworks, and optional transparent two-character inscription
plates. **Default: no semantic text, no inscriptions, no annual animal in
the month composition.** 2172 × 724 opaque 8-bit RGB JPEGs, embedded sRGB.
A candidate collection, not an astronomical resolver or cultural certification.

![24 term artwork gallery](preview-terms.jpg)

[12 Gregorian month gallery](preview-months.jpg) ·
[Optional real Chinese inscription specimens](preview-inscriptions.jpg).

- [Catalog with stable term IDs, longitude, labels and source paths](catalog.json)
- [ImageGen prompts](prompts.md)
- [Artwork-first design policy](../../../../../Design/Artwork-Presentation.md)
- [Design, projection and cultural references](../../../../../Design/Artwork-Solar-Terms-R1.md)

The two side motifs are independently usable. For each Gregorian month,
select the left edge of the first solar term starting in that month and
the right edge of the second, with a smooth center-paper transition. The
source pixels outside the merge band are unchanged before JPEG encoding.
Never select a regional art variant by guessing ethnicity or locale.
The term labels are actual Unicode characters, with Traditional and
Simplified variants where different. Songti font-based plates are an
optional typographic study, **not authentic handwritten calligraphy**;
the font files are not included. Native language, artwork and cultural
review are required before release. Existing 192 legacy monthly JPEGs
and Lunar R0 studies remain unchanged, no default bundle changes.

Verify with `python3 -B Tools/verify_solar_term_catalog.py` from repository root
(Pillow + NumPy). The verification proves format, integrity and layout
recipe, not calendar-engine behavior, cultural certification or print.
