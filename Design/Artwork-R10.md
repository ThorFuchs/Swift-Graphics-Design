# ART-R10 — The Zodiac Celestial Figures Edition

**Candidate, 2026-12-17.** Artistic companion variant of ART-R9 Zodiac
Starlight. Additive, preserving all previous artwork byte-for-byte,
including the minimal non-figurative zodiac set. No Swift API, schema,
bundled-resource or renderer integration changes.

| Edition | Seasonal profile | Months | Delivery bytes | Minimum recorded contrast |
| --- | --- | ---: | ---: | ---: |
| [The Zodiac Celestial Figures](../Assets/SeasonalHeaders/zodiac-celestial-figures/v1/README.md) | northern-temperate-zodiac-evening-sky-figural | 12 | 5,235,923 | 5.347:1 |

Together with previous waves: sixteen editions, 192 distinct monthly
candidate assets, 97,516,294 delivery JPEG bytes (previews and
metadata excluded).

## Romantic celestial atlas

Each plate pairs a fine, transparent classical zodiac motif painted
into an original ART-R9-style wash with a separately rendered constellation
figure. The geometric layout, star coordinates, line incidence,
glyph and month mapping are intentionally unchanged from ART-R9.
The new rendering uses larger magnitude-dependent star cores, softly
diffused champagne halos, subtle glints for bright stars, and a
feathered luminous line with a fine translucent center. The star
pattern remains legible over the motif rather than being replaced
by the animal, figure or symbolic object.

| Month | Constellation | Figurative motif |
| --- | --- | --- |
| January | Taurus | Gentle bull, extended horns |
| February | Gemini | Two classical draped twins |
| March | Cancer | Softly stylized celestial crab |
| April | Leo | Serene lion in profile |
| May | Virgo | Classical draped maiden and wheat |
| June | Libra | Antique balance scales |
| July | Scorpius | Delicate, non-threatening decorative scorpion |
| August | Sagittarius | Mythological centaur with traditional bow |
| September | Capricornus | Traditional sea-goat |
| October | Aquarius | Draped water-bearer and amphora |
| November | Pisces | Two fish and a wispy connecting ribbon |
| December | Aries | Gentle woolly ram |

The classical figures are artistic interpretations and only loosely
aligned to the actual constellation geometry, not an anatomically
exact historical or astronomical chart. The visual motifs are original
interpretations, not copies of a particular atlas. Cancer and Scorpius
are part of the classical zodiac set and deliberately stylized
without aggressive detail; Sagittarius is a cloth-draped mythical
figure, not a combat scene. The collection cannot guarantee individual
viewer comfort. Night, twilight and dawn hues are artistic, not observing
timestamps. See [ART-R9](Artwork-R9.md) for seasonal convention,
astronomical caveats and data-source documentation.

## Layers and custody

For each month, the original R9 watercolor and chart composite acted
as edit target and geometric placement guide, respectively. April's
Leo figurative painting is the collection's sole additional visual
style reference, used for the other eleven. Built-in ImageGen produced
the independent figurative watercolor variants without intentionally
drawing the stellar geometry or sign glyph. A separate deterministic
[ART-R10 overlay utility](../Tools/render_zodiac_figural_overlay.py)
renders the exact existing [ART-R9 geometry sidecar](../Assets/SeasonalHeaders/zodiac-starlight/v1/constellation-layouts.json).
The light points have the same coordinates and path connectivity and
use the same catalogue field stars. The glow and core radius are a
decorative treatment of magnitude, not photometry. A tiny glow fringe
is clipped from the title-safe region of the transparent overlay.
Noto Sans Symbols supplies the same zodiac glyph (font program not
included).

The [provenance sidecar](../Assets/SeasonalHeaders/zodiac-celestial-figures/v1/figurative-provenance.json)
records the exact parent geometry SHA-256, parent commit, per-month
geometry/glyph identity, parent watercolor and chart composite hashes,
new figurative ground, radiant RGBA overlay and final composite master
SHA-256. Original PNG backgrounds, overlays and masters remain separate;
only the delivery JPEGs and descriptive evidence are distributed.
The d3-celestial BSD-3-Clause data attribution and XHIP source credit
continue to apply and the original license notice is included.

Example overlay replay, using the same appropriate local font file
described in ART-R9:

```sh
python3 Tools/render_zodiac_figural_overlay.py Assets/SeasonalHeaders/zodiac-starlight/v1/constellation-layouts.json 4 /path/to/NotoSansSymbols-VariableFont_wght.ttf /tmp/leo-overlay.png
```

## Presentation and qualification

Existing `rhoe.artwork-edition.v2` schema, dark artwork with `#F8FAFC`
ink, opaque 2172 × 724 RGB 3:1 JPEG (quality 92, 4:4:4,
embedded sRGB ICC). No embedded titles; the sign glyph remains a
decorative mark. Same title-safe rect as ART-R9 (x=.34, y=.20,
width=.32, height=.50), top-left normalized. All covered pixels in
the decoded JPEG are checked for a 4.5:1 minimum contrast, with a
5.0:1 design margin. Prefer contain; use the no-art fallback or move
non-fitting localized headings outside the image.

```sh
python3 -B Tools/verify_artwork_catalog_r10.py
python3 -B Tools/verify_artwork_catalog_r10.py --pixel-proof --schema
```

Replays 192 JPEGs and all previous artwork contracts; additionally
checks exact source geometry reference and per-month provenance,
original license continuity, title-safe contrast, unique source and
delivery digests. The verifier checks provenance linkage, not the
undistributed PNGs; transparent overlay title exclusion is also checked
during local compositing. Candidate-only: owner art/rights review,
consumer typography, layout, accessibility and print qualification
remain open. No Swift code or tests changed; no automatic SwiftPM
inclusion.
