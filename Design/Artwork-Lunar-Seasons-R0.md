# Lunar Seasons Collection — LUNAR-R0 discovery

**Design discovery, 2026-12-17, not an admitted artwork edition.** 
Proposed collection name: The Lunar Seasons Collection / 農曆四季
(simplified 农历四季). An original Chinese-inspired annual and seasonal
calendar-art resource family. This is intentionally not an extension of
the Gregorian-only 12-month edition schema. All 16 ART-R0–R10 candidate
editions (192 monthly artworks) remain unchanged.

## Intent

The twelve traditional Chinese zodiac animals are distinct from the
Western zodiac constellations. An annual animal artwork remains fixed
for the whole traditional Chinese lunisolar year; quiet seasonal or
festival-specific paper backgrounds vary. Fire is conveyed with subtle
cinnabar and warm ink tones; the Fire Horse is not a mythical burning
animal. A restrained, contemporary ink-wash and watercolor language,
inspired by Chinese painting and paper arts, replaces the night sky.

This is an original interpretation, not a reconstruction of a specific
historical work or claim of cultural authenticity. Traditional Chinese
culture is diverse and differs by region and community. Do not mix in
unrelated Japanese, Korean or other visual conventions, use pseudo-Chinese
lettering, imitate a named artist or make claims of zodiac personality,
luck or prediction. Chinese-language and culturally informed visual
review are required before admission. Lunar New Year is celebrated in
multiple cultures; this edition is specifically Chinese-inspired.

A localized optional year label (e.g. 丙午年) is rendered from verified
characters by a Chinese font. It is not generative lettering or a
fabricated artist seal. Support Simplified/Traditional Chinese as
distinct language/script preferences, e.g. 馬 / 马. No language inferred
solely from appearance, ancestry, region or device locale.

## Calendar scope

Chinese traditional Agricultural Calendar (農曆 / 农历) is lunisolar.
Twelve lunar months of 29 or 30 civil days form a normal year; a
leap month repeats a numbered month in a year with thirteen months.
Chinese New Year is first day of first lunar month, not fixed to
February, and not necessarily Gregorian January 1 or the solar term
立春. Use the New Year boundary for this art family, not the
different year-label convention used by some astrology practices.

Editorial date scope: seven Chinese years, 2025–2031 inclusive.
The year start is a civil calendar date based on HKO published
Gregorian–lunar conversion tables, using the Chinese UTC+08:00
calendar convention (Hong Kong civil dates for this source).
Intervals are [startDate, nextStartDate). No astronomical ephemeris
or calendar conversion engine is provided here.

| Year start | Year ends exclusively | Animal / phase | Gan-Zhi 年 | Lunar months |
| --- | --- | --- | --- | ---: |
| 2025-01-29 | 2026-02-17 | Wood snake | 乙巳年 | 13 (leap 6) |
| 2026-02-17 | 2027-02-06 | Fire horse | 丙午年 | 12 |
| 2027-02-06 | 2028-01-26 | Fire goat/sheep | 丁未年 | 12 |
| 2028-01-26 | 2029-02-13 | Earth monkey | 戊申年 | 13 (leap 5) |
| 2029-02-13 | 2030-02-03 | Earth rooster | 己酉年 | 12 |
| 2030-02-03 | 2031-01-23 | Metal dog | 庚戌年 | 12 |
| 2031-01-23 | 2032-02-11 | Metal pig | 辛亥年 | 13 (leap 3) |

羊 is intentionally labeled goat/sheep rather than asserting a single
universal interpretation. The 60-year Gan-Zhi cycle combines the ten
heavenly stems and twelve earthly branches. The five traditional
phases (Wu Xing) can inform an editorial pigment palette, not claims
of astrology: wood muted green, fire warm cinnabar, earth ochre,
metal pearl/silver, water muted ink blue. The design palette is
our own interpretation, not a universal rule.

See [proposed year coverage](../Assets/CalendarArt/lunar-seasons/discovery-v0/year-coverage.json).
A complete lunar animal sequence cycles every 12 years, while the
combined phase/animal identity repeats after 60 years. Extend
systematically when warranted; no distant future dates are implied.

## Seasonal composition and festivals

Chinese seasonal rhythm has a particularly useful independent system:
the 24 solar terms (二十四節氣 / 二十四节气). They follow the Sun,
seasonal observations and agricultural practice, not lunar-month
numbering; their traditional origin was the Yellow River region.
Seasonal art should not imply identical ecology across all China.

Proposed seasonal background layers, chosen by resolved lunar month
or a separately resolved solar term; examples are editorial designs,
not official month-specific festival assignments:

| Period or festival | Selection key | Motif direction |
| --- | --- | --- |
| Spring Festival 春節 / 春节 | Lunar 1.1 | restrained vermilion, plum blossom, New Year decoration |
| Lantern Festival 元宵節 / 元宵节 | Lunar 1.15 | softly glowing paper lanterns |
| Qingming 清明 | Solar term, generally early April | rain, willow, quiet remembrance; not generic celebration |
| Spring into summer | Solar terms / seasonal theme | new foliage, bamboo, dilute jade ink |
| Dragon Boat Festival 端午節 / 端午节 | Lunar 5.5 | Zongzi in bamboo leaves, hints of water |
| High summer | Solar terms / seasonal theme | lotus and leafy water motifs |
| Qixi 七夕 | Lunar 7.7 | quiet ribbon or subtle paired birds, optional |
| Mid-Autumn Festival 中秋節 / 中秋节 | Lunar 8.15 | moon, mooncake, osmanthus-inspired warm accents |
| Double Ninth 重陽節 / 重阳节 | Lunar 9.9 | restrained autumn flowers |
| Late autumn | Solar terms / seasonal theme | ochre leaves, soft mist, change of ink tone |
| Winter Solstice 冬至 | Solar term | warm winter paper, bare branches, pale ink |
| Year end | Last lunar month; eve is last civil day | closing winter motif, anticipation of renewal |

Festival dates are cultural observance dates, not legal public holidays.
Festival-specific visuals may be selected only when appropriate to a
user/renderer; not every day or month needs a festival motif. Avoid
auto-duplicating a festival in a repeated leap month. For a leap month,
use a neutral seasonal background or a documented variant of the
repeated month's ordinary background. Its identity must include a
leap-month flag.

## Resource model: generate components rather than duplicates

Proposed, not a committed schema or Swift API:

- Annual animal asset: stable identity for a resolved cycle year,
  transparent artwork. Within a year use the exact same source bytes,
  pose, scale and anchor; phase color can vary across years.
- Seasonal ground asset: independent panoramic paper artwork with
  quiet left animal zone, central title and a far-right vignette.
- Festival ground or decoration: optional, selected by actual resolved
  lunisolar/solar festival rule, not fixed Gregorian month number.
- Optional locale-aware year text, month heading and festival label:
  fully separate text/typography; glyphs are not embedded into the animal
  or ground. Preview compositions include the year text only as a
  demonstration.
- Renderer receives resolved year identity, lunarMonthNumber (1...12),
  isLeapMonth, referenceCivilDate, optional festival/solarTerm IDs and
  explicit locale/script; define rules in the temporal/calendar engine.
- Gregorian views can span two Chinese years or lunar months; do not
  pretend one year animal represents all days in the Gregorian month.
  Use an explicit reference date for the header, or a dual/boundary
  treatment. In a lunisolar month view year+month+isLeapMonth is the
  identity. No date arithmetic based on 12 fixed offsets.

Seven animals + twelve reusable basic grounds = nineteen original
component illustrations before optional festival/solar-term variants.
These can compose 84 regular-month layouts plus three leap-month
layouts in the proposed seven-year scope (87 total), rather than
generating 87 unrelated animal portraits. A neutral same-year animal
fallback preserves identity when a background or festival variant is
missing. The first proposed full production wave is 2026 Fire Horse:
one animal and all twelve normal lunar months; remaining six years
are not generated yet.

## Discovery specimen

[Three Fire Horse style studies](../Assets/CalendarArt/lunar-seasons/discovery-v0/README.md)
demonstrate one identical transparent horse asset with three independent
3:1 art grounds: Spring/Lantern Festivals, Duanwu and Mid-Autumn. The
horse is a warm diluted ink/cinnabar artwork with a fixed normalized
placement converted to canvas pixels, not regenerated per scene.
The three delivery JPEG specimens use a separately rendered, vertically
arranged 丙午年 annotation, dark title-safe rectangle
(x=.34, y=.20, width=.32, height=.50) and sRGB ICC. Measured minimum
title contrast is 8.253:1. Only the preview has festival and lunar
month titles. These are exploratory visuals, not a completed annual
edition or a complete calendar mapping. No Swift code, bundle or
prior catalog changes.

## Source and research references (consulted 2026-12-17)

- Hong Kong Observatory, [Gregorian–Lunar conversion tables, 1901–2100](https://www.hko.gov.hk/en/gts/time/conversion.htm);
  individual annual tables for 2025–2032.
- HKO, [date confirmation 2025–2030](https://www.hko.gov.hk/en/Observatorys-Blog/109092/No-Lunar-New-Year%E2%80%99s-Eve-on-the-30th-Day-for-Five-Consecutive-Years),
  [Agricultural Calendar](https://www.hko.gov.hk/en/education/astronomy-and-time/time-service/00413-the-chinese-agricultural-calendar-explained.html),
  [year, month and solar-term distinction](https://www.hko.gov.hk/en/education/astronomy-and-time/time-service/00506-what-year-is-it-today.html),
  [Heavenly Stems and Earthly Branches](https://www.hko.gov.hk/en/gts/time/stemsandbranches.htm).
- UNESCO Intangible Cultural Heritage, [Spring Festival](https://ich.unesco.org/en/RL/spring-festival-social-practices-of-the-chinese-people-in-celebration-of-traditional-new-year-02126),
  [Twenty-Four Solar Terms](https://ich.unesco.org/en/RL/the-twenty-four-solar-terms-knowledge-of-time-and-practices-developed-in-china-through-observation-of-the-suns-annual-motion-00647),
  [Dragon Boat Festival](https://ich.unesco.org/en/RL/dragon-boat-festival-00225).
- Hong Kong Education Bureau, [Mid-Autumn Festival educational context](https://www.edb.gov.hk/attachment/en/curriculum-development/kla/eng-edu/Chi_Fest/Mid-AutumnFestival/TimeToThinkA.html).
- [Hong Kong 2026 festival date confirmation](https://www.info.gov.hk/gia/general/202505/16/P2025051300353.htm);
  distinguish observed holidays from actual festivals.
- Upper Canada District School Board, [Chinese festivals and customs](https://vlc.ucdsb.ca/chinesefestivals).
- The Metropolitan Museum of Art, Maxwell K. Hearn,
  [Chinese Painting](https://www.metmuseum.org/de/essays/chinese-painting)
  (general brush-and-ink, painting and calligraphy context; not a visual
  reference provided to the image generator).
