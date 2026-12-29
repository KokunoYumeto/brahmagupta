# ब्रह्मगुप्तः · Brahmagupta: two books of astronomy, in Sanskrit and English

> **The English is being redone (since 29 December 2026).** Thirty-four entries of the glossary of the first book name the *Sūryasiddhānta* translation of 1860, with William Dwight Whitney's notes, as the basis of their English. Whitney had decided beforehand that this astronomy must have come from the Greeks, and such words as epicycle, anomaly, and node carry that claim into the text. Some words for gods and rites are not right yet either, and 1.3 still opens like the Book of Genesis. The glossary is being made again from what Brahmagupta, Pṛthūdaka, Bhāskara, and other old astronomers say about their own words, and the translation is being gone through again with the Sanskrit. The Sanskrit text is not affected. [Which sources are not used, and why](https://github.com/KokunoYumeto/nilakantha/blob/main/SOURCES_NOT_USED.md).

Brahmagupta, the son of Jiṣṇu, wrote the *Brāhmasphuṭasiddhānta* in 628, when he was thirty. It sets out his own astronomy and his mathematics in full, with the rules for zero and negative numbers, cyclic quadrilaterals and indeterminate equations. The *Khaṇḍakhādyaka*, 37 years later, is a handbook of short rules for daily use. Here are both, with a new English translation, notes, and all data and programs.

**Earlier translations.** Others translated parts of the first book before us: H. T. Colebrooke chapters 12 and 18 (1817), Setsuro Ikeyama chapter 21 with the commentary of Pṛthūdaka (2003), V. D. Heroor and D. K. Rana chapter 12 (2014), and others. The second book was translated whole by P. C. Sengupta (1934), Bina Chatterjee (1970), and Peng Lü (2017, with the commentary of Bhaṭṭotpala). On 29 December 2026 this edition was compared, verse by verse, with those of them that we could read, and the first book also with the Sanskrit commentary of Sudhākara Dvivedin (1902). Where they had understood a verse better, ours was changed. What each of them did, what we could not reach, and what we changed: [first book](method/APPENDIX.md#4-what-went-wrong-plainly) and its [Appendix 6](book/brahmagupta_sanskrit_english.pdf), [second book](khandakhadyaka/read/appendices/text.md), [all changes](translation/changes_20261229.tsv). On the same day 13 fresh readers (Claude Opus 5.6 at effort high) compared all 1,099 verses with the Sanskrit commentary of Dvivedin and found all 52 mistakes that had been put into their copies; what they reported, and the comparison with Colebrooke, Ikeyama, and Sarma, was decided by Claude Opus 5.6 (at effort max).

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Brahmagupta_Two_Books_of_Astronomy_Sanskrit_and_English.epub) (EPUB, 0.8 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Brahmagupta_Two_Books_of_Astronomy_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

| | PDF | In the browser |
| --- | --- | --- |
| **Both books in one volume** | [Sanskrit and English](book/brahmagupta_two_books.pdf) (391 pp., 4.6 MB, [download](https://raw.githubusercontent.com/KokunoYumeto/brahmagupta/main/book/brahmagupta_two_books.pdf)) | |
| **First book · ब्राह्मस्फुटसिद्धान्तः** *Brāhmasphuṭasiddhānta*, 628 CE. 24 chapters and the appended *Dhyānagrahopadeśa*, 1,099 verses | [Sanskrit and English, with 1,390 notes and appendices](book/brahmagupta_sanskrit_english.pdf) (305 pp., 3.5 MB, [download](https://raw.githubusercontent.com/KokunoYumeto/brahmagupta/main/book/brahmagupta_sanskrit_english.pdf))<br>[English](book/brahmagupta_english.pdf) (92 pp., 0.8 MB, [download](https://raw.githubusercontent.com/KokunoYumeto/brahmagupta/main/book/brahmagupta_english.pdf))<br>[संस्कृतमूलपाठः](book/brahmagupta_sanskrit.pdf) (65 pp., 0.6 MB, [download](https://raw.githubusercontent.com/KokunoYumeto/brahmagupta/main/book/brahmagupta_sanskrit.pdf)) | [English](read/english.md)<br>[संस्कृतमूलपाठः](read/sanskrit.md)<br>[Chapter by chapter, with notes](#read-by-chapter-sanskrit--english--notes-together) |
| **Second book · खण्डखाद्यकम्** *Khaṇḍakhādyaka*, 665 CE. Handbook, supplement, and the verses in Bhaṭṭotpala's commentary, 248 verses | [Sanskrit and English, with 376 notes and appendices](book/khandakhadyaka_sanskrit_english.pdf) (85 pp., 1.1 MB, [download](https://raw.githubusercontent.com/KokunoYumeto/brahmagupta/main/book/khandakhadyaka_sanskrit_english.pdf)) | [Front page](khandakhadyaka/README.md)<br>[English](khandakhadyaka/read/english.md)<br>[संस्कृतमूलपाठः](khandakhadyaka/read/sanskrit.md) |

The first book is also on Hexagon: [`hexagon:2612.07900`](https://hexagonmath.org/abs/2612.07900). A version with both books in one volume, with the same text as here, has been under review there since 29 December 2026. The rest of this page is about the first book. The second has [a page of its own](khandakhadyaka/README.md).

---

# ब्राह्मस्फुटसिद्धान्तः · *Brāhmasphuṭasiddhānta* (628 CE)

**जिष्णुसुतब्रह्मगुप्तविरचितः ब्राह्मस्फुटसिद्धान्तः (ध्यानग्रहोपदेशसहितः, शक ५५० / ६२८ ई॰)** — २४ अध्यायाः ध्यानग्रहोपदेशश्च (१,०९९ पद्यानि)।

- **Chapter 20 blind restoration & 2024 Adyar comparison:** [Verse-by-verse comparison](ch20/COMPARISON.md) · [Frozen blind restoration](ch20/RESTORED.md) · [Chapter 20 appendix](ch20/APPENDIX.md)
- **Transcription, collation & standalone workflow tools:** [Transcription, collation, and open doubts](method/APPENDIX.md) · [Step-by-step workflow](method/WORKFLOW.md) · [Python tools](tools/)

*(Part of the [Modern LaTeX Manuscripts](https://github.com/KokunoYumeto/modern-latex-manuscripts) collection.)*

---

## Read by Chapter (Sanskrit + English + Notes Together)

| Ch. | Title | संस्कृतनाम | Sanskrit title (IAST) | What is in it | Read |
| --- | --- | --- | --- | --- | --- |
| 1 | Mean Motions | मध्यमगत्यध्यायः | *Madhyamagati* | The revolutions in a cycle and in a day of Brahmā, civil days elapsed, weekdays, mean longitudes | [Sanskrit & English](read/chapters/ch01.md) |
| 2 | True Motions | स्फुटगत्यध्यायः | *Sphuṭagati* | 24-entry Sine & Versed Sine tables, epicycles, daily motions, retrograde stations | [Sanskrit & English](read/chapters/ch02.md) |
| 3 | The Three Questions | त्रिप्रश्नाध्यायः | *Tripraśna* | Cardinal directions, latitude, gnomon shadows, ascensional differences, ascendant | [Sanskrit & English](read/chapters/ch03.md) |
| 4 | Lunar Eclipses | चन्द्रग्रहणाध्यायः | *Candragrahaṇa* | Moon & Earth shadow diameters, lunar latitude, eclipse durations, totality, color | [Sanskrit & English](read/chapters/ch04.md) |
| 5 | Solar Eclipses | अर्कग्रहणाध्यायः | *Arkagrahaṇa* | Parallax from the nonagesimal, the corrected time of the new moon, solar eclipse duration & bite | [Sanskrit & English](read/chapters/ch05.md) |
| 6 | Rising and Setting | उदयास्तमयाध्यायः | *Udayāstamaya* | Visibility corrections and heliacal rising and setting of planets | [Sanskrit & English](read/chapters/ch06.md) |
| 7 | Elevation of the Moon's Horn | शशिशृङ्गोन्नत्यध्यायः | *Śaśiśṛṅgonnati* | Bright part of the Moon, tilt and elevation of crescent horns, scale drawing | [Sanskrit & English](read/chapters/ch07.md) |
| 8 | Shadow of the Moon | चन्द्रच्छायाध्यायः | *Candracchāyā* | Daily lunar visibility, altitude, and gnomon shadow by night | [Sanskrit & English](read/chapters/ch08.md) |
| 9 | Conjunction of Planets | ग्रहमेलाध्यायः | *Grahamelana* | Planetary conjunctions in longitude, north–south separation, exact times | [Sanskrit & English](read/chapters/ch09.md) |
| 10 | Conjunction of Stars and Planets | भग्रहयुत्यध्यायः | *Bhagrahayuti* | 28 junction stars and Agastya, planet–star conjunctions, two-gnomon sighting | [Sanskrit & English](read/chapters/ch10.md) |
| 11 | Examination of Treatises | तन्त्रपरीक्षाध्यायः | *Tantraparīkṣā* | Critique of Āryabhaṭa, Śrīṣeṇa, Viṣṇucandra, Pradyumna, Lāṭadeva, and earlier works | [Sanskrit & English](read/chapters/ch11.md) |
| 12 | Mathematics | गणिताध्यायः | *Gaṇita* | Arithmetic, fractions, rules of three, series, cyclic quadrilaterals, excavations, shadows | [Sanskrit & English](read/chapters/ch12.md) |
| 13 | Supplement on Mean Motions | मध्यगत्युत्तराध्यायः | *Madhyagatyuttara* | Extra rules on elapsed days, intercalary months, omitted lunar days, the rulers of weekdays & hours | [Sanskrit & English](read/chapters/ch13.md) |
| 14 | Supplement on True Motions | स्फुटगत्युत्तराध्यायः | *Sphuṭagatyuttara* | Eccentric orbits, rational Sine approximation, sign ingresses, vyatipāta, Abhijit | [Sanskrit & English](read/chapters/ch14.md) |
| 15 | Supplement on the Three Questions | त्रिप्रश्नोत्तराध्यायः | *Tripraśnottara* | Prime-vertical altitudes, shadows, ascendants, elapsed time, polar days and nights | [Sanskrit & English](read/chapters/ch15.md) |
| 16 | Supplement on Eclipses | ग्रहणोत्तराध्यायः | *Grahaṇottara* | Scale drawings of eclipses, deflection Sines, 177-day motions, eclipse corrections | [Sanskrit & English](read/chapters/ch16.md) |
| 17 | Supplement on the Elevation of the Moon's Horn | शशिशृङ्गोन्नत्युत्तराध्यायः | *Śaśiśṛṅgonnatyuttara* | Scale constructions on a board for crescent and gibbous phases | [Sanskrit & English](read/chapters/ch17.md) |
| 18 | The Grinding | कुट्टाकाराध्यायः | *Kuṭṭākāra* | Indeterminate equations (the grinding), positive/negative/zero, surds, equations, Pell (`vargaprakṛti`) | [Sanskrit & English](read/chapters/ch18.md) |
| 19 | Observation | वेधाध्यायः | *Vedha* | Inverse rules from shadows, lamps, water reflections, wall heights, and eclipses | [Sanskrit & English](read/chapters/ch19.md) |
| 20 | Supplement on the Stack of Meters | छन्दश्चित्युत्तराध्यायः | *Chandaścityuttara* | Combinatorial enumeration, indexing, lookup, and pyramidal tables for poetic meters | [Sanskrit & English](read/chapters/ch20.md) · [Blind test](ch20/COMPARISON.md) |
| 21 | The Sphere | गोलाध्यायः | *Gola* | Spherical cosmology, Meru and the poles, orbits, Sine table & epicycles, armillary sphere | [Sanskrit & English](read/chapters/ch21.md) |
| 22 | Instruments | यन्त्राध्यायः | *Yantra* | Dial plates, bows, staffs, plumb lines, water clocks, perpetual-motion wheels | [Sanskrit & English](read/chapters/ch22.md) |
| 23 | Measures | मानाध्यायः | *Māna* | Nine measures of time, six seasons, deriving Earth's shadow diameter | [Sanskrit & English](read/chapters/ch23.md) |
| 24 | Names | संज्ञाध्यायः | *Saṃjñā* | Number-word conventions, four equatorial cities, chapter list, date (628 CE), closing rules | [Sanskrit & English](read/chapters/ch24.md) |
| D | Mental Calculation of the Planets | ध्यानग्रहोपदेशः | *Dhyānagrahopadeśa* | Appended 72-verse manual for computing planets, calendar, day length, and shadows mentally | [Sanskrit & English](read/chapters/chD.md) |

---

## Summary of What Is Here · ग्रन्थसङ्ग्रहः

**संस्कृतविवरणम् —** अस्मिन् कोषे जिष्णुसुतब्रह्मगुप्तविरचितस्य *ब्राह्मस्फुटसिद्धान्तस्य* (चतुर्विंशतिरध्यायाः ध्यानग्रहोपदेशश्च, १,०९९ पद्यानि) कृत्रिममेधया प्रतिलिखितः संपादितश्च संस्कृतमूलपाठः (`text/`, `read/sanskrit.md`, `book/brahmagupta_sanskrit.pdf`), संपूर्णः आङ्ग्लानुवादः (`translation/`, `read/english.md`, `book/brahmagupta_english.pdf`), सटीकं द्विभाषिकं पुस्तकं च (`book/brahmagupta_sanskrit_english.pdf`) समाविष्टानि सन्ति। संस्कृतपाठः सुधाकरद्विवेदिना संपादितात् काशीमुद्रणात् (१९०१–१९०२ ई॰) प्रतिलिपिं कृत्वा संवत् १५५४ (१४९७ ई॰) हस्तलेखेन १९६६ ई॰ मुद्रणेन च सह तुलयित्वा संपादितः। सर्वे ४०१ पदनिर्णयाः `text/edit.tsv` सञ्चिकायाम्, ३० पद्यनिर्णयाश्च `text/recast.tsv` सञ्चिकायाम् अङ्किताः सन्ति।

1. **AI-transcribed and collated Sanskrit text (`text/`):** **1,099 verses** across all 24 chapters and the appended *Dhyānagrahopadeśa* after Sudhākara Dvivedin's 1902 Benares print, collated against a 1497 CE Devanāgarī manuscript and the 1966 New Delhi edition (**1,091** in clean Sanskrit meter, **4** by classical prosodic license, **4** out of meter where no better reading is attested), together with the complete reversible decision logs ([`text/edit.tsv`](text/edit.tsv), **408** word edits including `12.16`, `16.31`, and all six Chapter 20 readings; [`text/recast.tsv`](text/recast.tsv), **30** whole-verse recasts; and [`text/ch20_proposals.tsv`](text/ch20_proposals.tsv), archiving the six applied Chapter 20 proposals).
2. **Complete English translation and glossaries (`translation/`):** All **1,099 verses** in 39 raw parts ([`translation/parts/`](translation/parts/)), produced in two independent passes (translator + fresh second reader, Google Gemini 4 Neon at extra high effort) with **1,390** structured notes (**804** term, **540** math, **32** open doubts, **14** slips), the words of his world with their witnesses ([`old_readers.tsv`](translation/old_readers.tsv), 118 quotations from Brahmagupta, his commentators, and old Sanskrit books, each with its English), aligned terminology ([`glossary.txt`](translation/glossary.txt), [`words.tsv`](translation/words.tsv)), and 8 verbatim excerpts from H. T. Colebrooke's 1817 translation ([`older_english.tsv`](translation/older_english.tsv)).
3. **Chapter 20 blind restoration and comparison (`ch20/`):** A blind restoration of Chapter 20 (*Chandaścityuttarādhyāya*) hashed and frozen in our local log (`SHA-256 e38f3b2e926687d20d8a471ae47e76a716dbda55b4cafed6c4b7323c26d89888`, 25 December 2026, 05:08:36 UTC) prior to opening Clemency Montelle's ICM 2026 paper ("Counting on the Past: The Birth of Combinatorics in Classical India", *Proc. ICM 2026*, Vol. 7, pp. 609–625, [doi:10.1137/25M180634X](https://doi.org/10.1137/25M180634X), CC BY 4.0) on the 2024 rediscovery of the Adyar Library Malayalam manuscript with two medieval commentaries (by Aditya Kolachana, Clemency Montelle, Kim Plofker, and K. Ramasubramanian, with B. Balaji and Abhijith Sreekumar), followed by a verse-by-verse comparison ([`ch20/COMPARISON.md`](ch20/COMPARISON.md)) and appendix ([`ch20/APPENDIX.md`](ch20/APPENDIX.md)).
4. **Reproducible transcription/collation workflow and standalone Python tools (`method/`, `tools/`):** Python 3 standard-library-only tools (zero external dependencies, zero hard-coded paths) for multi-witness alignment, deterministic Sanskrit meter checking, trap-calibrated manuscript reading, and single-occurrence reversible edit application.

---

## Repository Contents

```text
book/
  brahmagupta_two_books.pdf         Both books in one volume (391 pp.)
  brahmagupta_sanskrit_english.pdf  Three-part PDF (305 pp.: Part I English, Part II Sanskrit+English+1,390 notes, Part III 6 appendices)
  brahmagupta_english.pdf           English translation PDF (92 pp.: English, cited glossary, Colebrooke comparison)
  brahmagupta_sanskrit.pdf          संस्कृतमूलपाठः · Devanāgarī Sanskrit reading PDF (65 pp.)
  khandakhadyaka_sanskrit_english.pdf  The second book (85 pp.)

khandakhadyaka/       The second book: reading pages, text, translation, notes, method and programs (own README)

read/
  english.md          Complete English translation (24 chapters and the appended Dhyānagrahopadeśa, 1,099 verses)
  sanskrit.md         संस्कृतमूलपाठः · Complete AI-transcribed and collated Devanāgarī Sanskrit text (1,099 verses)
  chapters/           25 bilingual chapter pages (ch01.md .. ch24.md, chD.md) with all 1,390 notes

text/
  text.json           AI-transcribed and collated Sanskrit text (1,099 verses, with embedded provenance)
  edit.tsv            408 reversible word/phrase decisions (ch, no, old, new, whence, note; page numbers there are the pictures of the scan)
  recast.tsv          30 whole-verse replacements and insertions
  chapters.tsv        Chapter index (24 chapters and D: number, Sanskrit name, English name, contents)
  ch20_proposals.tsv  6 Chapter 20 improvements from the blind study (all 6 applied in edit.tsv)

translation/
  parts/              39 translated parts (bg_01_ch1p1.txt .. bg_39_chDp2.txt, 1,099 verses + 1,390 notes)
  glossary.txt        Aligned Sanskrit-to-English technical vocabulary
  glossary_cited.tsv  Glossary with its sources (87 rows, each with its places in the book)
  old_readers.tsv     The words of his world: 118 Sanskrit quotations with their English, in 33 groups
  older_english.tsv   8 verbatim comparison excerpts from H. T. Colebrooke (1817)
  changes_20261229.tsv  every change made after the reading beside Dvivedin, Colebrooke, Ikeyama, and Sarma: place, what, old, new
  words.tsv           85 term groups and how often each stands in the verses

ch20/
  RESTORED.md         Frozen blind restoration of Chapter 20 (unchanged since 05:08:36 UTC)
  FROZEN.txt          SHA-256 freeze record (local log)
  COMPARISON.md       Verse-by-verse comparison of the blind restoration vs. Montelle (2026)
  APPENDIX.md         Chapter 20 appendix: restored text, blind test, and prior scholarship
  check.py            Standalone executable check of all 20 verses (meter + combinatorics)

method/
  APPENDIX.md         "Transcription, Collation, and Open Doubts" (for general readers)
  WORKFLOW.md         Step-by-step manual & prompt templates for restoring another text
  reading-beside-dvivedin/  How the whole book was compared with the commentary of 1902: request to the 13 readers, the 52 planted mistakes, what they reported

tools/
  check_metre.py      Deterministic Devanāgarī -> IAST converter and āryā-family meter checker
  compare_witnesses.py Orthography-normalized witness alignment and diff generator
  plant_traps.py      Secret trap planter and reader calibration scorer
  apply_edits.py      Deterministic builder enforcing exact single-occurrence edit targets
  test_tools.py       End-to-end automated self-test for all four tools
```

---

## Quick Verification

All programs use Python 3's standard library only:

```bash
# 1. Run the standalone workflow tool self-tests
python tools/test_tools.py

# 2. Check Sanskrit meter across all 1,099 verses of text/text.json
#    (expects 1,091 clean, 4 classical license, 4 out of metre: 8.4, D.31, D.60a, D.71;
#     exits with status code 1 because those 4 known verses remain out of metre)
python tools/check_metre.py text/text.json

# 3. Verify all 20 Chapter 20 verses (meter + combinatorial calculations)
python ch20/check.py

# 4. Verify the frozen SHA-256 fingerprint of ch20/RESTORED.md
sha256sum ch20/RESTORED.md
# Expected: e38f3b2e926687d20d8a471ae47e76a716dbda55b4cafed6c4b7323c26d89888
```

---

## Witnesses, Rights, and Provenance · साक्षिणः अधिकारसूचना च

- **Base text:** Sudhākara Dvivedin's Benares edition (*The Pandit*, 1901–1902; public domain in the European Union and the United States, editor died 1910). Brahmagupta's original Sanskrit treatise (628 CE) is in the public domain worldwide.
- **Control witnesses (readings only):**
  - The 1966 critical edition (New Delhi): consulted for individual control readings (`whence = 66` or `ms66`) and for the commentary of Pṛthūdaka (864), of which single sentences are quoted with their pages; neither its full text nor its page images are included.
  - A Devanāgarī manuscript dated *saṃvat* 1554 (1497 CE, Bhṛgupura on the Revā; Bhau Daji Memorial, Mumbai): consulted only for textual readings (`whence = ms` or `ms66`); no photographs or crops of the manuscript are included.
- **Texts typed by others:** Takao Hayashi typed chapters 12, 18, 19, 20 and part of 21 (1993, revised 2002; CC BY-NC-SA). We compared our text with his, and some notes in `text/edit.tsv` say "so Hayashi". His text is not reproduced here. Mantha Srinivasu published chapters 12 and 18 in 2026; those files are restricted, and we have not seen them.
- **Who did what:** This is AI-produced work coordinated by Floris Alderliefste. Anthropic Claude Opus 5.6 typed the two prints from the scans (at effort high), read the manuscript of 1497 (four readers, at effort high), and decided on the text and checked samples of the translation (at effort max). Google Gemini 4 Neon (at extra high effort) weighed the remaining readings of the manuscript, translated all 1,099 verses in two independent passes (all 145 subagents ran on Gemini 4 Neon at extra high effort; initial batch coordination on 24 December ran on Google Gemini Helium at extra high effort), restored chapter 20, ran a fresh-context red-team audit of the *naṣṭa*/*uddiṣṭa* reversal hypothesis, wrote the comparison, the workflow and the tools, and compiled the initial `LuaLaTeX` GitHub reading PDFs and `pdfLaTeX` Hexagon deposit (`hexagon:2612.07900`). Google Gemini 4 Carbon (at high effort) verified and built the second-edition three-part layout, pure-Devanāgarī Sanskrit readers, and cross-reference checks. On 27 December Claude Opus 5.6 (at effort max) made the English of 39 verses clearer, most of which also stand in the second book, and put the references in the notes in order. Who made the second book is told on [its page](khandakhadyaka/README.md). On 29 December Claude Opus 5.6 (at effort max) chose the words of his world anew after the old commentators (gods, asuras, day of Brahmā, cycle, breath, and others), reworded 213 verses, added 14 notes, wrote most of the notes that name a commentator or a witness more plainly, and compared chapter 21 with the whole commentary of Pṛthūdaka; then three fresh readers (Claude Opus 5.6 at effort high) read the verses and notes concerned. How such words are chosen was decided by Floris Alderliefste: the meaning comes from the author and his commentators, no church words, and nothing of his culture is taken out.
- **Comparison excerpts & quoted translation:** H. T. Colebrooke, *Algebra, with Arithmetic and Mensuration* (London, 1817; public domain in the European Union and the United States). The quoted English translation of Chapter 20, verse 1 in `ch20/COMPARISON.md` is taken from Clemency Montelle, *"Counting on the Past: The Birth of Combinatorics in Classical India"*, *Proceedings of the International Congress of Mathematicians 2026*, Vol. 7, pp. 609–625 ([doi:10.1137/25M180634X](https://doi.org/10.1137/25M180634X)), © 2026 International Mathematical Union, published by SIAM under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **अधिकारसूचना (संस्कृतम्) —** मूलग्रन्थस्य अधिकाराः तस्य कर्तुः अथवा कर्तुः प्रतिनिधीनां उत्तराधिकारिणां वा सन्ति। ब्रह्मगुप्तस्य मूलसंस्कृतग्रन्थः (६२८ ई॰) सुधाकरद्विवेदिनः काशीमुद्रणं च (१९०१–१९०२ ई॰, संपादकनिधनं १९१० ई॰) यूरोपीयसंघे संयुक्तराज्ये च सार्वजनिकक्षेत्रे स्तः। यत्र कृत्रिममेधानिर्मिते प्रतिलिपिकरणे, अनुवादे, पाठसंशोधने, अक्षरविन्यासे च अस्माकमधिकाराः सन्ति, ते सर्वे CC0 1.0 इत्यनेन सार्वजनिकक्षेत्राय समर्पिताः सन्ति (`LICENSE` दृश्यताम्)। इदं संस्करणं शैक्षणिकाय अवाणिज्यिकाय च प्रयोजनाय प्रकाशितमस्ति, वयं च कमप्यविद्यमानमधिकारं न याचामहे। यदि अस्मिन् ग्रन्थे भवतामधिकाराः सन्ति अत्र प्रकाशने च भवतामापत्तिरस्ति, तर्हि कृपया GitHub-समस्यां (GitHub issue) उद्घाटयन्तु, वयं च तत् अपसारयिष्यामः।
- **Rights and license (English) —** The rights in the original work belong to its author or the author's representatives or heirs. Both Brahmagupta's original treatise (628 CE) and Sudhākara Dvivedin's Benares edition (1901–1902; editor died 1910) are in the public domain in the European Union and the United States. Where we hold rights, in the AI-produced transcription, translation, corrections and typesetting, they are dedicated to the public domain under CC0 1.0 (see `LICENSE`). This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.
- **Note on frozen `ch20/RESTORED.md`:** `ch20/RESTORED.md` is kept byte-for-byte identical to the pre-paper freeze (`SHA-256 e38f3b2e926687d20d8a471ae47e76a716dbda55b4cafed6c4b7323c26d89888`) so anyone can verify its SHA-256 digest. It therefore retains original working-folder relative filenames (`scan1902/`, `strips66/`, `ms1497/`, `scratch/ms_crops/`) referring to non-redistributed scans and detail crops; no scan images or host paths are included in this repository.

---

## The word list, and an invitation to check it

Each of the two books was translated with a list of its technical words: [the first](translation/glossary_cited.tsv), [the second](khandakhadyaka/read/appendices/words.md). It does not stand alone: [the Sanskrit words of all our books side by side](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/sanskrit.md) shows where the same word occurs in several of them, what each has for it, and why, where they differ. The old sentences on which the choices rest are in [`translation/old_readers.tsv`](translation/old_readers.tsv).

Nobody behind these editions is an expert on the language. They were made by a person who checks whether things make sense, and by AI models that know something about the language and about the mathematics. If you know better, please tell us in an [issue](https://github.com/KokunoYumeto/brahmagupta/issues): a word that is wrong or should be chosen differently, a mistake, a better way to do this. One line is enough.

## What the Blind Test Does Not Show

- **Training data and dates:** Google DeepMind's official model card for Gemini 4 Neon ([deepmind.google/models/model-cards/gemini-4-neon](https://deepmind.google/models/model-cards/gemini-4-neon/), published 18 November 2026) lists a **March 2026** knowledge cut-off, while Montelle's ICM 2026 paper ([doi:10.1137/25M180634X](https://doi.org/10.1137/25M180634X)) was published online on **13 July 2026** (CrossRef) with no earlier arXiv or OpenAlex preprint found. Still, because the Adyar rediscovery dates to 2024, we cannot rule out exposure to earlier conference talks, abstracts, or post-training sources. Three findings independently speak against memorization of Montelle (2026): the model missed the subject of verse 9, read *sopa* where the paper has *soma*, and had no hint of *akṣara-yantra* for verse 18(19).
- **Al-Bīrūnī's *India* (English, 1888):** Already has the foot of four syllables and the 17 two-foot rows for a 24-syllable *gāyatrī* meter. The model opened it only after the test, but it may know it from pre-training; `91` and `165` are not in it.
- **Standard *gāyatrī*:** 24 syllables is the standard *gāyatrī* example, so `91` and `165` follow once the rules are read out of verses `20.4` and `20.5`; the substantive evidence is reading those rules from the damaged witnesses, not the numbers alone.
- **Checksum and timestamp:** The SHA-256 digest shows that `ch20/RESTORED.md` has not changed since it was recorded; the timestamp comes from our own local log, not an external timestamping authority.
- **Topic tally (`16 / 3 / 1`):** In 16 of the 20 verses the subject matches Table 1, but the Sanskrit often names the subject itself. What counts is the rules read out of verses `20.4` and `20.5`.
- ***Naṣṭa* and *uddiṣṭa*:** That Brahmagupta reverses *naṣṭa* and *uddiṣṭa* is a strong hypothesis for `20.13`–`20.14` (where the meter rules out a simple copyist swap of the two words, and `20.13` multiplies while `20.14` divides) and plausible for `20.10b` and `20.8` (which works mathematically in both directions); `20.9` is genuinely open (and is not Piṅgala 8.24–25).

---

## Corrections Welcome

Readers who know Sanskrit, Indian astronomy, or Sanskrit prosody—and especially anyone working with further manuscripts or medieval commentaries—are invited to open an issue or pull request with corrections, alternative readings, or pointers to other damaged texts worth restoring with these tools.
