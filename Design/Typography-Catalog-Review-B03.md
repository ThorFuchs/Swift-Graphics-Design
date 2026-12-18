# Typography catalog review — B03: Handwritten, Script, Comic

**Date:** 2026-12-18
**Status:** DESIGN SHORTLIST ACCEPTED (user review, 2026-12-18) — no runtime/resource admission; all provisional defaults, conditional qualifications and reserve/hold distinctions remain subject to qualification.
**Related:** [Frozen taxonomy R1](Typography-Taxonomy-R1.md) · [B01](Typography-Catalog-Review-B01.md) · [B02](Typography-Catalog-Review-B02.md).

## 1. Classification boundary

The design shortlists B01 and B02 have 45 distinct families, excluding aliases/alternatives; B02 is accepted design-side. This block initially proposed 19 and now has 20 design-accepted distinct family identities, 9 handwritten, 6 script, 5 comic, including the Uncial Antiqua addition chosen during B04 review. This is a quality/intent shortlist (65 across 8 of 20 categories), not a final count or shipment; no force-fitting to a numeric quota. The B04 user review updates the working aspiration to approximately 100 families, not a hard cap or quota.

- handwritten: human-made handwriting and manuscript hand models: everyday writing, notebook annotations, personal notes, outlines/sketches, connected everyday cursive, marker writing, explicitly scoped school handwriting, and the historical Latin uncial bookhand. Connection of letters alone does not make a script. Historical inspiration alone does not migrate all blackletter or ornamental families into handwritten; specific primary design intent wins.
- script: deliberately crafted calligraphic/lettering idioms, from formal penmanship to brush, chancery, monoline and signature-like compositions. Connection and flourishes do not make a family ornamental by themselves.
- comic: typographic dialogue, narration, captions, sound effects and expressive illustration lettering. A comic style is neither a universal label for handwriting nor a synonym for poor legibility.
- ornamental: letterforms designed primarily as ornament/initials (B05); graffiti: urban lettering (B04); grunge: intentional damaged/worn letterforms (B06). Caps, brush, informality, historic origin, bounce, etc. are otherwise orthogonal metadata. No duplicate classification.

## 2. Handwritten — 9 design-accepted families

| Selector | Family | Disposition/intent |
|---|---|---|
| handwritten.default | Caveat | Baseline; default R1 candidate; authentic everyday annotations, notebook or journal, multiple weights |
| handwritten.sketch | Architects Daughter | Baseline; architectural sketches, diagram annotations, neat upright personal lettering |
| handwritten.playful | Mali | Baseline; friendly, youthful informal handwriting; 6 weights plus italics |
| handwritten.connected | Pecita | W2; authentic connected everyday handwriting, exceptional prior coverage and contextual shaping |
| handwritten.tall-caps | Amatic SC | W2; slender hand-lettered small-cap forms for labels, headings, calendars, handmade artifacts; not condensed or ordinary body text |
| handwritten.pen | Kalam | New; quick slanted ballpoint/fine felt pen, personal notes, three weights |
| handwritten.marker | Shantell Sans | New; expressive artist-inspired marker handwriting, variable weight/informality/bounce/spacing; classified by marker intent, not name or display metadata |
| handwritten.school-grundschrift | Playwrite DE Grund | New; researched German Grundschrift model, for explicit school-related use or a model of carefully formed handwriting; does not claim to be an international school standard |
| handwritten.uncial | Uncial Antiqua | B04 supplement user decision; rounded historical Latin manuscript handwriting, not a modern school hand; OFL-1.1; Latin display-capable design intentionally classified by manuscript hand, not display purpose; see [B04 supplement](Typography-Catalog-Review-B04-Supplement.md) for exact evidence |

Sources: [Caveat](https://github.com/googlefonts/caveat), [Architects Daughter](https://github.com/googlefonts/architectsdaughter), [Mali](https://github.com/googlefonts/Mali), [Pecita](https://github.com/googlefonts/pecita), [Amatic SC](https://github.com/googlefonts/AmaticSC), [Kalam](https://github.com/itfoundry/kalam), [Shantell Sans](https://github.com/arrowtype/shantell-sans), [Playwrite research](https://github.com/TypeTogether/Playwrite), [Primarium](https://www.primarium.info/), [Playwrite DE Grund source metadata](https://github.com/google/fonts/blob/main/ofl/playwritedegrund/METADATA.pb). Google Fonts metadata identifies OFL for the listed distributed families; Pecita's upstream/W2 Font Squirrel archive has OFL evidence. Exact artifact licenses remain a qualification gate, not certified by this review.

Playwrite is a noteworthy typeface-generation/research project deriving models from regional handwriting teaching; do not make it an approved fifth superfamily or import many models. The DE Grund selection is explicit; other regional systems (including German LA/VA/SAS and Australian Foundation styles) remain reserve for an intentional education feature. Compare Patrick Hand, Indie Flower, Coming Soon, Schoolbell, Caveat Brush, Marck Script and Edu NSW ACT Foundation if a distinct need emerges. No duplicate variants just because available.

**Pecita W2 evidence:** the retained Font Squirrel witness Pecita.otf v5.4 SHA-256 0fd219fa9e1414750db7d99eec3e2fbf4c7aacc2bd21a56228f962084c97eade, 4,759 mapped codepoints, 212/212 Western Latin and 69/69 modern Greek test characters. Source describes contextual connection, decompositions, localized substitution, ligatures and diacritic support. Do not equate cmap with correct shaping. PECITA is a special connected handwriting choice, not a silent fallback for all creative families.

## 3. Script — 6 proposed families

| Selector | Family | Disposition/intent |
|---|---|---|
| script.calligraphic | Great Vibes | Baseline; R1 default candidate, flowing formal titles, notices, elegant letters |
| script.spencerian | Ballet | Baseline formerly script.ornamental; expressive Spencerian calligraphy and optical-size axis; unlike standalone ornamental initials |
| script.brush | Pacifico | W2; expressive weighty connected brush script inspired by American surf culture; retro provenance metadata, primary brush lettering |
| script.monoline | Sacramento | New; refined fine, near-constant stroke contrast, partially connected display script, modern elegant stationery |
| script.chancery | Tangerine | New; 16th/17th-century italic chancery inspiration, strong ascenders, lower x-height, short headings at larger size |
| script.signature | Mrs Saint Delafield | New; delicate signature-like script from the revived Charles Bluemlein collection, use for invented/stylized typeset name lines or decorative inscriptions, not authentic signatures |

Sources: [Great Vibes](https://github.com/googlefonts/great-vibes), [Ballet foundry](https://www.omnibus-type.com/fonts/ballet/), [Ballet upstream](https://github.com/Omnibus-Type/Ballet), [Pacifico](https://github.com/googlefonts/Pacifico), [Sacramento](https://github.com/googlefonts/SacramentoFont), [Tangerine](https://github.com/googlefonts/TangerineFont), [Mrs Saint Delafield](https://github.com/googlefonts/mrssaintdelafield), [Bluemlein collection design account](https://github.com/google/fonts/blob/main/ofl/mrssaintdelafield/DESCRIPTION.en_us.html).

Ballet's optical size axis is verified 16–72. Reserve Dancing Script, Lobster, Allura, Alex Brush, Pinyon Script, Yellowtail, Kaushan Script and Mr Dafoe as useful comparators, not additional admissions in this wave. Do not classify all historic calligraphy under retro; a faithful chancery model is script. Pacifico retains its retro mood as a tag. All three legacy script entries are accounted for; the former hand.* five candidates are all retained under handwritten. Default script and script.default should resolve to script.calligraphic only when qualified. No executable migration yet.

## 4. Comic — 5 proposed families

| Selector | Family | Disposition/intent |
|---|---|---|
| comic.default | Comic Neue | New default proposal (replaces provisional Komika Text only if user approves); readable approachable comic-style mixed-case text, 3 weights and italics, OFL |
| comic.dialogue | Delius | New; purpose-designed comic lettering derived from a comics artist's handwriting, round marker feel; actual dialogue and narration |
| comic.classic | Balloon Talk | New; deliberately different large/small capitals for classic speech bubbles, official creator reports 319 characters, 26 Latin-script languages; package provenance/license/coverage hold until exact archive is inspected |
| comic.action | Bangers | New; expressive superhero comic cover and exclamation lettering, not generic poster display |
| comic.cartoon | Bubblegum Sans | New; lively cartoon captions and illustrated/sticker headlines; 1930s-inspired lettering, explicitly classified by its cartoon expression rather than historic origin |

Sources: [Comic Neue](https://github.com/crozynski/comicneue), [Delius upstream](https://github.com/googlefonts/delius), [Delius original designer description mirror](https://www.fontspace.com/delius-font-f11988), [Delius OFL](https://github.com/google/fonts/blob/main/ofl/delius/OFL.txt), [Balloon Talk designer](https://www.casper.tw/free-fonts/balloon-talk/), [Bangers](https://github.com/googlefonts/bangers), [Bubblegum Sans design](https://github.com/google/fonts/blob/main/ofl/bubblegumsans/DESCRIPTION.en_us.html).

**Komika Text:** R1 provisional default candidate, conceptually genuine balloon lettering; original creator's historical [Komika project README mirror](https://github.com/tobias-hamann/research-comic-vol1/blob/d9c534cc2fa11bbe77e73e752a4ac30fb75ce966/fonts/Komika.txt) describes a 50-font project, including actual balloon text. But [mirrored Apostrophic Labs notice](https://github.com/andypiper/tych-split/blob/69a7cd93fbcaec5f6d7636cb0d7974fcbf236a42/LICENSE-KOMIKA.txt) allows broad use as-is and restricts modified repackaging/re-release or sale; exact package redistribution/embedding permissions for our use need authoritative, font-specific confirmation. Site mirrors were readable through GitHub connector, original site not retrievable; other font directories show inconsistent license labels. No claim that Komika is prohibited or OFL; hold pending explicit evidence. Do not equate zero-cost use with app redistribution. Recommend Comic Neue as simpler default to qualify with all six styles; Delius for actual dialog lettering, no silent fallback. Comic Relief (metric-compatible Comic Sans MS alternative), Delius Unicase/Swash Caps, Chewy, Sniglet and Ceviche One are comparison reserves; no import of the entire Komika family or commercial comic font systems. Speech bubble outlines/shapes belong in graphics assets/engine geometry, not Dingbats.

## 5. Direct binary probes — selected current distribution faces

Fetched these eight actual Google Fonts files from the repository main branch via its contents API; read sfnt cmap (Unicode platform 0 and Windows Unicode platform 3, format 4 verified consistent), selected GSUB feature tags and fvar. Byte counts/blob SHA below identify the tested binary; no files added to the repository. ASCII is U+0020–U+007E inclusive. German probe is exactly ÄÖÜäöüßẞ€„“– (12 characters); modern Greek is 24 standard uppercase + 24 lowercase + final sigma, monotonic accents and diaeresis characters (69). Mapping is a necessary but insufficient condition for rendering and typography.

| Family ID | Filename | Git blob SHA | Bytes | ASCII | German | Greek |
|---|---|---|---:|---:|---:|---:|
| delius | `Delius-Regular.ttf` | `1564fde4878cb417568a9c8781329ec386802974` | 77,488 | 95/95 | 11/12 (missing ẞ) | 1/69 |
| comicneue | `ComicNeue-Regular.ttf` | `88e9417f0e247c141adbcaa2464107d8d5b55aa1` | 57,248 | 95/95 | 11/12 (missing ẞ) | 0/69 |
| bangers | `Bangers-Regular.ttf` | `9b0f8c1f1b45e7bb4971b7d6a8604f9aacacdd32` | 93,148 | 95/95 | 12/12 | 0/69 |
| bubblegumsans | `BubblegumSans-Regular.ttf` | `0bc52756af0ca0650295aecc15a68bc107182952` | 38,844 | 95/95 | 11/12 (missing ẞ) | 1/69 |
| greatvibes | `GreatVibes-Regular.ttf` | `a1327ff3b862246f1f253639040edcc473e5f3a9` | 457,588 | 95/95 | 12/12 | 4/69 |
| ballet | `Ballet[opsz].ttf` | `2909d80c423b8619b15e9fcee660d445e11d6761` | 134,000 | 95/95 | 12/12 | 4/69 |
| shantellsans | `ShantellSans[BNCE,INFM,SPAC,wght].ttf` | `e40efb056c7f4ff149b5840277adeaaca5aeb8b9` | 1,284,736 | 95/95 | 12/12 | 2/69 |
| playwritedegrund | `PlaywriteDEGrund[wght].ttf` | `a7981ff287283cc26949ec166ad99c02ebc45a5d` | 340,728 | 95/95 | 12/12 | 0/69 |

Great Vibes distribution metadata lists greek-ext, but the inspected file only maps 4/69 test characters (ΛΩλπ); rely on actual font artifacts not advertised subsets. Delius, Comic Neue and Bubblegum Sans lack uppercase sharp S in this regular witness, while Bangers includes it; none of these eight are comprehensive Greek fonts. No automatic fallback or fabricated uppercase rendition. Use explicit coverage diagnostics; controlled creative font coverage profiles may limit supported scripts/text and allow a deliberate caller-selected compatible style instead. Existing W2 Pecita witness remains particularly strong for Greek. Qualification must test case-sensitive/uppercase stylized glyph appearance, accents, punctuation, glyph overhang, contextual ligatures/joins, line height, clipping, export and actual platform shaping; never infer shape from cmap or glyph ID alone.

- Shantell Sans's tested variable upright binary has wght 300–800, INFM 0–100, BNCE -100–100, SPAC 0–100, calt among others. This is a good test of deterministic optional axis controls beyond weight; preserve a pinned preset initially, don't expose nonstandard axes unqualified, check per-face size and optionally select static instances. Upright alone is ~1.28 MB; italic not measured here.
- Ballet opsz 16–72 from fvar confirms dedicated optical design. Great Vibes GSUB contains calt, liga, init, fina and many stylistic sets. Playwrite DE Grund wght 100–400, calt and numerous stylistic sets. For scripts/connected handwriting distinguish required/standard contextual shaping from optional programming ligatures; the mono policy disabling discretionary operator ligatures must not accidentally break joined text. Pixel/outline rendering should preserve exact source string and visual-cluster mappings.

## 6. Font Squirrel triangulation and scope

The archived user-provided Font Squirrel tag/classification PDF identifies Handdrawn, Script, Calligraphic and Comic as distinct classifications plus overlapping style/tool tags (brush, felt-tip, ink, marker, pencil, quill, calligraphic, flowing, handwritten, comic). The live [comic tag](https://www.fontsquirrel.com/fonts/list/tag/comic) was retrievable and lists Bubblegum Sans, Ceviche One, Helsinki, etc.; individual classical classification pages (handdrawn/script/calligraphic/comic) and several other tag pages were not retrievable in the research interface; [handdrawn tag](https://www.fontsquirrel.com/fonts/list/tag/handdrawn) yielded no listed families. Cross-referenced prior W2 and upstream project sources instead of treating access failures as absent fonts. No fresh full font specimens rendered across all proposed families, no complete font/license qualification, no lock update or production selector changes.

**Next:** B04 graffiti, blackletter and display, where earlier Playfair Display, Cinzel, Syncopate, Ultra, Alfa Slab One, Bebas Neue and other poster candidates await classification. Keep reserve/hold distinct from shortlist; pairings follow all seven catalog reviews.
