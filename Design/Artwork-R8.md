# ART-R8 — The Gentle Wildlife

**Candidate, 2026-12-17.** Additive asset-only wave building on ART-R0
through ART-R7. No Swift API, default resource bundle, prior artwork or
schema changes.

| Edition | Seasonal profile | Months | Delivery bytes | Minimum recorded contrast |
| --- | --- | ---: | ---: | ---: |
| [The Gentle Wildlife](../Assets/SeasonalHeaders/gentle-wildlife/v1/README.md) | central-europe-native-wildlife-vignettes | 12 | 5,827,542 | 9.686:1 |

Together with previous waves: fourteen editions, 168 distinct monthly
candidate assets, 86,992,664 delivery JPEG bytes (previews and metadata
excluded).

## Wildlife vignette cycle

A zoological companion to ART-R7 botanical still lifes, distinct from
the broader ART-R4 woodland landscape compositions. Each independent
portrait presents one native Central European animal in a relaxed
natural pose, with a tiny patch of seasonal habitat at the left edge.
A complementary botanical or habitat vignette at the right edge
suggests the season without depicting a complete landscape. Soft pigment
washes and luminous cotton paper keep the middle visually quiet.

| Month | Animal | Habitat vignette |
| --- | --- | --- |
| January | Red fox | Snow, frosted grasses, winter twigs |
| February | Eurasian red squirrel | Pine cones, frost, evergreen twigs |
| March | European brown hare | Crocuses, budding willow |
| April | Eurasian blue tit | Fresh spring foliage and blossom |
| May | Orange-tip butterfly | Cuckooflower, spring meadow |
| June | European hedgehog | Ferns and white wildflowers |
| July | Roe deer fawn | Summer grasses, cornflowers |
| August | European hamster | Ripe wheat, field grasses |
| September | Common kingfisher | Reeds and subtle water ripples |
| October | European badger | Autumn oak leaves and acorns |
| November | Tawny owl | Oak branch, muted November mist |
| December | European robin | Frost, rose hips, snowy twigs |

The mapping is artistic, not a calendar of species activity, regional
occurrence or exact phenology. Habitats and local populations vary; the
field hamster is a native wild animal with restricted distribution,
not a claim that the species is commonly encountered. Wildlife and
plants are decorative illustrations, not scientific identification plates.

Editorial brief: calm solitary animals, no aggressive behavior, violent
or predation scenes, snakes, spiders, rats or mice. A field hamster is
included explicitly, not a substitute depiction of another rodent.
No claim can be made that all viewers will have the same reaction to
any particular animal.

General ecological background consulted 2026-12-17 (not visual references):

- NABU Baden-Württemberg, [Schmetterlings-Garten](https://baden-wuerttemberg.nabu.de/natur-und-artenwissen/insekten/schmetterlinge/wissenswertes-ueber-schmetterlinge/schmetterlings-garten).
- BfN, [Feldhamster (Cricetus cricetus)](https://www.bfn.de/sites/default/files/BfN/natura2000/Dokumente/mam_criccric.pdf).
- NABU, [Vogelgarten im Winter](https://www.nabu.de/aktiv-werden/naturnah-gaertnern/tiere-im-garten/vogelfreundlicher-garten/vogelgarten-im-winter).

## Presentation

Existing `rhoe.artwork-edition.v2` schema, light artwork with
`#282D25` ink, opaque 2172 × 724 RGB 3:1 JPEG (quality 92, 4:4:4,
embedded sRGB ICC). No embedded titles. All twelve images use the
standard light rectangle, identically across months:

| x | y | width | height |
| ---: | ---: | ---: | ---: |
| .34 | .20 | .32 | .60 |

Coordinates are normalized, top-left, y-down; always read the per-asset
metadata. All covered pixels in each decoded delivery JPEG are evaluated
against the ink, with the established 4.5:1 qualification minimum and
additional 5.0:1 design margin. Prefer contain, not center cropping; if
localized text does not fit, position it outside the art or use the
no-art fallback. Title preview is illustrative, not selectable art or
production typography.

## Custody and qualification

Twelve individually generated original ImageGen PNG masters (one
January fox style reference and eleven independent animal/habitat
compositions). No external image references. All source PNGs retained
separately. Manifests record source and delivery SHA-256, exact delivery
size and per-asset title treatment. Prompt records are provenance, not
deterministic recipes. Contact sheet visually reviewed for animal
identity, peaceful poses, seasonal consistency, clear title zones and
absence of excluded motifs.

```sh
python3 -B Tools/verify_artwork_catalog_r8.py
python3 -B Tools/verify_artwork_catalog_r8.py --pixel-proof --schema
```

The latter requires Pillow and jsonschema. Replays all 168 delivery
JPEGs, dimensions, ICC, SHA-256, schema, month identity, exact directory
inventory, frozen title treatment, contrast witnesses, combined
uniqueness and ART-R6 Japanese specimen metadata/preview dimensions
and ICC. Source hashes attest to the source files during packaging; the
verifier does not reconstruct or fetch the undistributed PNG masters.

Candidate-only: prior artwork, catalogs and verification contracts remain
unchanged. Maintainer art and license review, consumer-specific typography,
layout, accessibility and print qualification remain open. No Swift code
changes or Swift tests. No automatic inclusion in SwiftPM.
