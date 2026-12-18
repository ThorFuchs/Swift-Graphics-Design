# B04 supplement — Blackletter terminology and biblical manuscript lettering

**Date:** 2026-12-18
**Status:** Discovery / design proposal — pending explicit selection; no taxonomy change, no resource admission.
**Related:** [B04](Typography-Catalog-Review-B04.md), [R1 taxonomy](Typography-Taxonomy-R1.md).

## Terminology

Blackletter is the typographic umbrella for the Latin broken-letter traditions (German: Gebrochene Schriften); Fraktur is a particular subfamily, alongside Textura (Gotisch), Rotunda (Rundgotisch) and Schwabacher. See [Fachhochschule Aachen classification poster](https://zhq-blog.fh-aachen.de/wp-content/uploads/2024/06/Lehrfoerderung_Poster_klein.pdf), [DIN classification discussion](https://www.typeoff.de/blackletter-resources/) and [Fraktur in Typolexikon](https://www.typolexikon.de/fraktur-schrift/). Recommendation: retain canonical English class blackletter; localize the German display label as "Gebrochene Schriften" (optional explanatory subtitle "Fraktur & Gotik"). Gothic is ambiguous with American sans-serif naming and Fraktur is too narrow; do not rename, add aliases or modify the frozen taxonomy without explicit selection.

## Western Latin manuscript typography

Gutenberg's 42-line Bible used a dense Textura associated with liturgical books, not Fraktur in the narrow sense ([ARETE](https://uclab.fh-potsdam.de/arete/de/artefacts/textura-der-gutenberg-bibel), [Columbia comparison of manuscript/print](https://exhibitions.library.columbia.edu/exhibits/show/type_to_print/item/7597)). Retain Pirata One for clean, legible modern Textura-inspired headings. Add one candidate:

- **blackletter.manuscript — Missaali**, Tommi Syrjänen. CTAN v2.0 font distributed under OFL; documentation LPPL. Inspired by Bartholomew Ghotan's 1488 Missale Aboense. Extremely convincing late-medieval Textura with abbreviation signs and Lombardic initials; not a modern everyday font; admits tightly scoped display/period-artifact use only, subject to explicit coverage/shaping checks. [CTAN package and README](https://ctan.org/tex-archive/fonts/missaali). Keep original text unmodified; no silent substitutions/abbreviation insertion or inferred modern punctuation.
- Gutenberg Textura (Dieter Steffmann) is a comparison reserve/hold, commonly labeled freeware; no verified package-level redistribution permission. 1456 Gutenberg commercial/personal-use split does not meet our policy for the free edition.
- **display.uncial — Uncial Antiqua** (optional comparison, not another blackletter). Latin rounded uncial-inspired display lettering, distinct from Textura and Fraktur; useful for early-medieval manuscript atmosphere without Greek text. [Google Fonts package](https://github.com/google/fonts/tree/main/ofl/uncialantiqua), OFL file Git blob `4171fd7daad5cc50d032d6a11ec2503917561e36`. Actual tested Regular binary `4e801dc5faa225e11cab23ebe99c7daa47e0a76d` does not cover normal Greek. Not to be used as Greek facsimile.

## Greek and Byzantine traditions

Greek Byzantine majuscule and minuscule are not Western Latin blackletter. Greek Font Society (GFS) original [majuscule series](https://www.greekfontsociety-gfs.gr/typefaces/majuscule) and [16th-century history](https://greekfontsociety-gfs.gr/typefaces/16th_century) identify several interesting distinct designs. Recommend one display slot and one separate ornamental candidate for B05, not another top-level class or a hidden language/style matrix:

| Proposed or reserve selector | Family | rationale / evidence |
|---|---|---|
| display.byzantine | GFS Nicefore | Greek majuscule forms rooted in 5th–7th century Byzantine bookhands. OFL-1.1 indicated by [Fedora](https://packages.fedoraproject.org/pkgs/gfs-nicefore-fonts/gfs-nicefore-fonts/); explicit Greek-context display use, not general Greek coverage. |
| ornamental.byzantine | GFS Eustace | Byzantine woodcut lettering/initials in historic religious editions; excellent complement for B05. OFL-1.1 indicated by [Fedora](https://packages.fedoraproject.org/pkgs/gfs-eustace-fonts/gfs-eustace-fonts/); compare exact character mapping and suitability for initials. |
| reserve | GFS Jackson | Digital revival of the 1788 type made for the edition of the 5th–6th-century Codex Bezae; OFL-1.1 [Fedora](https://packages.fedoraproject.org/pkgs/gfs-jackson-fonts/gfs-jackson-fonts/); close comparison to Nicefore, no automatic duplicate. |
| reserve | GFS Complutum | Greek minuscule tradition of the early 16th-century Complutensian Polyglot Bible; OFL [CTAN](https://ctan.org/pkg/gfscomplutum); candidate if a distinct early Greek printed book hand is necessary. |

Original GFS download archives / complete exact license notices / cmap and actual shaping not yet tested. Distribution package references support the proposed open license but do not constitute release admission.

### Unicode distinction and a direct witness

Greek modern monotonic coverage is not equivalent to historical polytonic coverage. [Unicode §7.2](https://unicode.org/versions/Unicode16.0.0/core-spec/chapter-7/) describes precomposed and combining sequences; Greek Extended U+1F00–U+1FFF contains the precomposed forms. Historic glyph styles are a font design property, not ordinarily separate codepoints. Some specific historic signs, abbreviations, overlines and ligatures may need extra support; never use Mathematical Fraktur as Greek/Latin presentation substitutes. Byzantine musical notation is out of scope.

Read actual regular/upright first-file binaries in Google Fonts main and enumerated Unicode cmap format 4 and 12; the witness checks unique scalar mappings (including space if present), not visual marks/positioning, glyph substitution, complete polytonic block or platform shaping. Test strings: "Ἐν ἀρχῇ ἦν ὁ λόγος" in NFC and NFD, "ἀἁἂἃἄἅἆἇᾀᾁᾂᾃᾄᾅᾆᾇᾼῷ", and the prior 69-letter modern Greek witness.

| Font binary | Git blob SHA | Bible phrase NFC (incl. space) | NFD | extra polytonic | modern Greek |
|---|---|---:|---:|---:|---:|
| EBGaramond[wght].ttf | `52d34b86ec20977f222ce37e8158e6b3002c0a31` | 14/14 | 16/16 | 18/18 | 69/69 |
| LibertinusSerif-Regular.ttf | `3312de54add3209f9a590dd75a2209c1e4c61d9f` | 14/14 | 16/16 | 18/18 | 69/69 |
| UncialAntiqua-Regular.ttf | `4e801dc5faa225e11cab23ebe99c7daa47e0a76d` | 1/14 | 1/16 | 0/18 | 1/69 |

Thus two existing serif candidates already offer promising polytonic scalar support for ordinary text. Nicefore would add the distinct classical Byzantine appearance, not merely coverage. Uncial Antiqua is a Latin display comparison. No changes to the current R1 vocabulary, shortlist count, default bindings or source lock in this addendum. Propose Missaali + Nicefore pending explicit user acceptance; Eustace defer to B05 and Uncial Antiqua optional. User may choose none, some or all; original B04 status unchanged.
