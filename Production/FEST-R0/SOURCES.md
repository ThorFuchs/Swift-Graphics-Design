# Sources for FEST-R0

Assignment and coverage use Hong Kong Observatory civil dates (UTC+08:00)
from the [Gregorian–Lunar Calendar Conversion Tables](https://www.hko.gov.hk/en/gts/time/conversion.htm).
The derived `occurrences-2027-2076.tsv` fixture records civil date and ID for
each of the 750 observed occurrences, with its annual HKO source. The horizon
contains 50 complete Gregorian years. The HKO describes day-level uncertainty
for certain long-range astronomical calculations close to local midnight.
Coverage is the outcome of that published snapshot, suitable for production
planning and regression checks.

- [HKO: Chinese Agricultural Calendar](https://www.hko.gov.hk/en/education/astronomy-and-time/time-service/00413-the-chinese-agricultural-calendar-explained.html) and [Chúxī, 29- and 30-day months](https://www.hko.gov.hk/en/Observatorys-Blog/109092/No-Lunar-New-Year%E2%80%99s-Eve-on-the-30th-Day-for-Five-Consecutive-Years).
- [HKO: solar terms and ecliptic longitude](https://www.hko.gov.hk/en/gts/time/24solarterms.htm). Qīngmíng is 15° and Dōngzhì is 270°. The fixture records their civil dates.
- [Huaihua municipal notes on festival customs](https://eng.huaihua.gov.cn/enghuaihua/c133481/202209/c49c87174e0a4ccebafa5775941c7253.shtml). Illustrative customs with local variation, including Chúxī, Lantern Festival, Duānwǔ, Zhōngyuán, Mid-Autumn and Chóngyáng.
- [Academy of Contemporary China and World Studies on Qīngmíng](https://english.scio.gov.cn/featured/chinakeywords/2024-08/30/content_117397247.htm) and [Hunan's account of Lóngtáitóu](https://enghunan.gov.cn/hneng/News/Text_News/202302/t20230221_29253070.html).
- [Hangzhou Lingyin Temple: Buddha birthday observance](https://www.lingyinsi.org/detail_18534.html). The source documents one Chinese Buddhist tradition on lunar 4.8.
- [Guangdong historical writing on Tiānkuàng and airing books and clothes](https://www.gdwsw.gov.cn/wsbl/content/post_35922.html).
- [Hubei culture and tourism: Qīxī legend and craft customs](https://wlt.hubei.gov.cn/hbsfwzwhycw/mtgz/xwdt/202508/t20250829_5758589.shtml) and [Guangzhou Tianhe: Zhūcūn Qǐqiǎo heritage](https://www.thnet.gov.cn/jjjc/xxgk/gzdt/content/post_10976929.html).
- [Yancheng gazetteer excerpt: Sānyuán observances, including Xiàyuán](https://szw.yancheng.gov.cn/art/2017/12/28/art_541_329731.html) and [Hong Kong intangible heritage inventory](https://www.hkichdb.gov.hk/download/837d4c3c-0d08-4b08-883d-9cd1c67fe4ae) for the distinctions among particular Yu Lan observances.
- [UCDSB library guide on Chinese festivals](https://vlc.ucdsb.ca/chinesefestivals) for the Lābā and Dōngzhì food associations.
- [Asian Art Museum: brush painting vocabulary](https://education.asianart.org/resources/a-visual-vocabulary-of-brushstrokes/). The project's own Jiangnan January pair supplies the visual technique reference.

Sources inform motifs and civil dates. Prompts ask for original editorial
paintings. Each regional or religious association in `motifs.tsv` has an
editorial review requirement. The HKO field is date provenance. The source
for a specific practice belongs in editorial metadata.
