# SOLAR-R1 — The Twenty-Four Seasons / 二十四節氣

Candidate original decorative artwork collection, 2026-12-17.
First edition: Yellow River Seasons — historically informed temperate
central/northern China-inspired still lifes, not a phenology map or a claim
of a historically canonical icon set.

## Research and cultural boundaries

The shared Chinese 24-term cycle is astronomically defined by apparent
solar ecliptic longitude in 15° increments. Use the actual term identity,
not a zodiac sign, lunar month number, meteorological forecast, or Gregorian
date approximation. The origin lies in the Yellow River region. UNESCO
documents the widespread adoption across different communities and
distinct local practices (Zhuang Frost Festival; Jiuhua Beginning of Spring
ritual). Names and longitudes remain shared; the customs and ecology differ.
Snow motifs evoke a northern/central climate, not all China. The South and
Yangtze region can experience milder winter and different crop phenology.
Do not treat ethnic groups as stylistic synonyms or assert a regional
invented zodiac. No regional selector inferred from a user's language,
ethnicity or location.

Future independently opt-in visual interpretations, not implemented here:
- Jiangnan Water & Mist: lower Yangtze / Jiangnan water, willow, rice, lotus,
  fog, rain and mild winter, with regional phenology research.
- Lingnan Botanical Seasons: subtropical southern China, appropriate
  local flora and seasonal crops, optional Lingnan-influenced painting
  language only after informed cultural review.
- A separate technique axis may distinguish xieyi (expressive freehand
  ink), gongbi (meticulous brushwork) or mogu (boneless washes).
  These are artistic approaches, not calendar schools or interchangeable
  stand-ins for regional culture. The first cycle is contemporary
  xieyi-inspired watercolor, not a claim of practitioner-authored
  traditional painting.

The motifs are editorial interpretations, not historically prescribed
pictograms nor an ethnographic taxonomy. Some food traditions vary by
region (e.g. Dongzhi tangyuan versus dumplings), and this first edition is
a northern/central nature direction with occasional broadly recognizable
seasonal symbols, not an exclusive regional ritual inventory. Keep
festival artwork a separate family; no mandatory recurring festival motif.
Chinese-native language and cultural review is an admission gate.

## Resource contract

A separate `art.solar-term-edition.v1` catalog keyed by 24 stable term IDs
and longitude, with two distinct side vignettes and quiet middle on a
consistent 2172 x 724 RGB sRGB paper-art canvas. The default master has no
functional heading, zodiac animal or other overlays. Optional artistic
two-character inscriptions use verified Traditional/Simplified strings
and independent decorative placements, subject to language/style review.
Do not promise a blank central text zone. See [policy](Artwork-Presentation.md).

Traditional sequence starts at Lichun (315°) then 330°, 345°, 0° ... 300°.
Group six terms in each of four traditional seasons. Two starts per
Gregorian month in the Chinese reference civil calendar, January = terms
23/24, February = 1/2, etc. December = 21/22. Calendar data, not this catalog,
is authoritative: the consumer resolves term starts from an ephemeris or
validated published table and a specified civil-time convention. A Gregorian
month also contains days in a third term carried over from the previous
month; the design deliberately selects *the two starts*, not the two
longest intersections. If a target calendar/time-zone convention yields a
different number of starts, return an explicit unsupported/multiple-candidate
state or select an explicitly configured reference-month mapping. Never
silently invent a term or use unrelated zodiac assets.

### Projection modes

- Day: use the term interval containing the chosen instant or explicitly
  defined civil-day reference instant. Do not truncate astronomical
  boundaries to midnight by accident.
- Week: calculate duration of intersection of the queried week interval
  and each resolved consecutive half-open solar-term interval. Choose
  greatest duration (typically one wins but 3/4 splits can occur regularly;
  exact ties are possible for instant-based intervals). Tie-break by the
  interval containing the week midpoint (half-open boundaries); if
  unavailable, earliest start. The calendar engine owns week convention,
  TZ/DST and duration, never locale-guess in the asset catalog.
- Gregorian month: use term A's left edge and term B's right edge;
  combine on matching canvas with a smooth fade through only central
  paper (40–60% of width). No crop of the outer motif and no mirrored art.
  The composed pixels retain sources exactly outside the transition before
  optional delivery compression. Use a single shared style edition, not
  cross-region automatic combinations. Final output is a new rendition
  of the two source IDs, not independent generative artwork.
- Zhou/day annual animal: optional future alternate two-layer variant:
  exact fixed animal source on one side and one selected term vignette on
  the other, never three competing subjects. Gregorian month deliberately
  omits year animal. If week crosses Chinese New Year, use an explicit
  reference instant for annual identity or omit annual figure; Chinese
  New Year boundary remains distinct from Lichun. Existing lunar R0
  discovery stays unchanged. No annual-animal composite is required in
  this first set.

Catalog owns images, stable ids, translations, compositions, provenance
and optional layer descriptors only. No calendar computations in the
art package; no Swift API, default bundled resources, live data or
changes to previous 16 candidate Gregorian editions (192 artworks).

## Sources (accessed 2026-12-17)

- UNESCO, [24 Solar Terms cultural heritage](https://ich.unesco.org/en/RL/the-twenty-four-solar-terms-knowledge-of-time-and-practices-developed-in-china-through-observation-of-the-suns-annual-motion-00647).
- Hong Kong Observatory, [24 Solar Terms](https://www.hko.gov.hk/en/gts/time/24solarterms.htm),
  [2026 Gregorian–Lunar conversion table](https://www.hko.gov.hk/en/gts/time/calendar/pdf/files/2026e.pdf).
- Zhejiang government / China Daily, [Minor Snow and northern seasonal conditions](https://www.ezhejiang.gov.cn/2024-11/22/c_1047710.htm).
- China Culture, [Minor Snow and regional climatic differences](https://en.chinaculture.org/focus/focus/2010xiaoxue/2010-11/22/content_399806.htm).
- Asian Art Museum, [brush painting vocabulary](https://education.asianart.org/resources/a-visual-vocabulary-of-brushstrokes/).
- Shanghai Museum, [Chinese painting schools and approaches](https://www.shanghaimuseum.cn/mu/frontend/pg/m/article/id/RI00004055).
- Met, [Chinese calligraphy](https://www.metmuseum.org/de/essays/chinese-calligraphy).
- Smithsonian National Museum of Asian Art, [Chinese calligraphic arts](https://asia-archive.si.edu/learn/chinas-calligraphic-arts/).

Review original images and composed renditions for compositional balance,
no artifacts or pseudo-text, and source fidelity. All images are generated
original contemporary interpretations, no replicas of specific cultural
objects or paintings. Release requires owner, cultural/language, rights,
consumer integration and platform/print review.
