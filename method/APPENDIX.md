# Appendix: Transcription, Collation, and Open Doubts

Brahmagupta composed the *Brāhmasphuṭasiddhānta* (628 CE) in strict Sanskrit verse—almost entirely in the *āryā* meter, where every half-verse must sum to an exact count of rhythmic beats (morae) and obey fixed foot boundaries. Writing mathematics and astronomy in verse aided memory; fourteen centuries later, it also gives an editor an independent sieve, because almost every typo, dropped syllable, or garbled number leaves a detectable break in the rhythm or in the arithmetic.

When we began, we found no typed Sanskrit text of all 24 chapters and the appended *Dhyānagrahopadeśa*. Takao Hayashi had typed chapters 12, 18, 19, 20 and part of 21 (1993, revised 2002); we used his text as a control. This appendix records what witnesses we started from, the steps that produced the text behind this translation, six side-by-side examples, what went wrong along the way, and what stays open.

---

## 1. What We Started From

Three textual witnesses were used:

1. **The 1902 Benares print (Sudhākara Dvivedin).** Published in *The Pandit* (1901–1902) with Dvivedin's Sanskrit commentary; public domain (Dvivedin died in 1910). Used as our base text and checked against a second copy in Chicago. Transcribed directly from page scans, it held **1,090 verses**: **1,008** clean in meter, **8** by classical prosodic licence, and **74** out of meter. Where Dvivedin's manuscripts lacked a verse, he openly supplied his own Sanskrit reconstructions (e.g. `18.70`, `18.98`); elsewhere, lines were displaced between verses or marred by Devanāgarī misprints (*n*/*v*, *p*/*y*, *dh*/*p*, stray footnote asterisks).
2. **The 1966 critical edition (New Delhi).** Used strictly as a control witness—only individual readings were weighed, never taken over as a whole. Its printed text is heavily corrupted by misprints: of **1,071** transcribed verses, only **351** scanned cleanly (**31** by licence, **689** out of meter). Yet it descends from another manuscript branch and preserves lost verses and authentic readings missing from 1902, especially in Chapter 20 and the appended *Dhyānagrahopadeśādhyāya* (Chapter D).
3. **A Devanāgarī manuscript dated *saṃvat* 1554 (1497 CE).** Copied at Bhṛgupura on the Revā river and preserved in 60 photographs (Bhau Daji Memorial, Mumbai). Folio 1 (`1.1`–`1.16`) is lost, and it ends after Chapter 24 without Chapter D. It shares occasional scribal slips with the 1966 print (showing a shared line of transmission), yet it is clear, old, and nearly whole. Only textual readings were extracted; no photographs are reproduced.

We also note two prior digital transcriptions of individual chapters: **Takao Hayashi** typed chapters 12, 18, 19, 20, and part of 21 (1993, revised 2002; distributed via GRETIL under CC BY-NC-SA); we used Hayashi's text strictly as an external control to cross-check our readings (where notes in `edit.tsv` record "so Hayashi"), and took nothing over from it. **Mantha Srinivasu** published chapters 12 and 18 with an English translation on 28 November 2026 (Zenodo, restricted files); we have not seen those files.

Two historical gaps also mattered. Balabhadra's eighth-century commentary is lost, and Pṛthūdakasvāmin's ninth-century commentary was available in print only in part (on chapter 21 it stands complete in the edition of 1966, pp. 1611 to 1651); Dvivedin had no commentary on Chapter 20 (*Chandaścityuttarādhyāya*, on meters and combinatorics) and left it unexplained. (In 2024 a Malayalam-script palm-leaf manuscript at the Adyar Library preserving Pṛthūdaka on Chapters 16–20 and a second anonymous commentary on Chapter 20 was rediscovered; our blind test of Chapter 20 against the first published report of that discovery appears in the Chapter 20 appendix.)

---

## 2. The Steps, in Order

Every stage separated *reading* from *judging* and put a deterministic test between them.

1. **Blind transcription from scans.** Six readers (Claude Opus 5.6 at high effort) typed the 1902 and 1966 prints from cropped page strips without seeing each other's output, instructed to type every misprint and broken letter exactly as printed so silent corrections could not hide errors.
2. **Programmatic comparison.** A Python script normalized routine Sanskrit spelling differences (nasals, doubling after *r*, *b*/*v* swaps, word breaks) and aligned both prints verse by verse, outputting **4,671** genuine difference lines.
3. **Meter as a mechanical sieve.** A deterministic Python checker verified mora counts (`30 + 27` for *āryā*, `30 + 30` *gīti*, `27 + 27` *upagīti*, `27 + 30` *udgīti*, plus standard syllabic meters) and every internal *gaṇa* boundary.
4. **Calculation as an independent test.** Python scripts recomputed trigonometric tables, planetary revolutions, and combinatorial rules directly from the Sanskrit words, settling disputes where rival readings scanned identically.
5. **Manuscript reading with planted traps.** Four readers (Claude Opus 5.6 at high effort) read the 60 photographs of the 1497 manuscript in four quarters against our working text, producing **1,316** report lines (**436** answers to targeted questions, **871** unprompted differences, and **9** structural notes). To test whether readers were genuinely reading the hand rather than echoing expectations, **40 words** were secretly altered in their comparison copies (10 per quarter, swapping plausible terms such as "multiplied"/"divided", "Sun"/"Moon", or "five"/"seven"). The readers caught **39 of 39** findable traps (the 40th lay in `5.26`, which the manuscript omits). None of the planted words entered the text.
6. **Weighing all remaining manuscript readings.** Four hundred and sixty-two manuscript readings that had not yet been judged individually (62 of them metrical and shared with 1966) were weighed verse by verse against grammar, meter, calculation, and Dvivedin's commentary by Gemini 4 Neon (at extra high effort). **41** readings across 39 verses were adopted by Claude Opus 5.6 (at effort max) and **51** variants kept for the notes. Every accepted change was recorded in a reversible TAB log (`edit.tsv` for word edits, `recast.tsv` for whole-verse replacements or insertions) requiring the old text to occur **exactly once**, then re-checked by program. With the later ones, **438** decisions stand today (**408** word edits, **30** recasts: **257** `ms66`, **100** `66`, **38** `print`, **16** `ms`, **13** `metre`, **10** `editor`, **4** `conjecture`), yielding **1,099 verses**: **1,091** clean in meter, **4** by classical licence (`12.59`, `14.12`, `18.18`, `24.10`), and **4** out of meter (`8.4`, `D.31`, `D.60a`, `D.71`).
7. **Translation as a final audit.** All 1,099 verses (39 parts) were translated in two fresh passes by Gemini 4 Neon (at extra high effort)—translator working from a primary-Sanskrit glossary, followed by an independent second reader checking every sentence against the Sanskrit—producing **1,327** notes (**763** term, **517** math, **33** doubt, **14** slip). During the initial translation batch on 24 December (19:57–01:14 UTC), the session coordinator dispatching the Gemini 4 Neon subagents ran on Google Gemini Helium (at extra high effort); all 145 subagents and all subsequent work (462-reading pass, 61 re-translated verses, Chapter 20 blind restoration, and LaTeX typesetting) ran on Gemini 4 Neon (at extra high effort). After the 462-reading pass updated 61 verses, all 61 were re-translated with a second reading. Finally, a random sample of **33** verses (one per chapter plus eight re-translated) was checked against the Sanskrit by Claude Opus 5.6 (at effort max): **32 of 33** were right in sense, and the single failure (`20.19`) exposed an unapplied print corruption. A sentence that refuses to translate cleanly almost always marks a damaged reading.

Others have used machine learning on ancient texts in different ways: *Ithaca* (Assael et al., *Nature* 2022) and *Aeneas* (Assael et al., *Nature* 2025) are specialized neural models trained on large epigraphic corpora to restore lacunae, attribute date and provenance, and find parallels in damaged Greek and Latin stone inscriptions, while the *Vesuvius Challenge* (2023–2024) applies synchrotron X-ray CT virtual unwrapping and ink-detection models to read unopened carbonized Herculaneum papyri. Here we trained no custom model and uncovered no hidden ink: general-purpose models read legible pages of existing witnesses, and every reading had to pass independent, non-AI checks—Sanskrit meter, mathematical calculation, planted calibration traps, and full translation—inside a reversible edit log.

---

## 3. Six Examples, Side by Side

### 1. Arithmetic decides where meter cannot (`2.7`, Versed Sine table)

| Witness | Reading (number-words read right to left) | Values | *Āryā*? |
|---|---|---|---|
| 1902 print | `शरवसुनन्दाः ... नवाङ्कार्काः` | `985`, `1299` | Yes |
| 1497 MS & 1966 (restored) | `वसुशरनन्दाः ... नवागार्काः` | **`958`**, **`1279`** | Yes |

Both scan cleanly. Brahmagupta's own Sine table (`2.2`–`2.5`, $R = 3270$) gives the 12th Sine as `2312` and the 10th as `1991`, so the Versed Sines must be $3270 - 2312 = \mathbf{958}$ (`vasu-śara-nanda`) and $3270 - 1991 = \mathbf{1279}$ (`nava-aga-arka`). Arithmetic settles the text unambiguously.

### 2. Grammar, derivative, and a translator's question (`2.43`)

| Witness | First half of `2.43` | Effect |
|---|---|---|
| 1902 print | *(stray line from 2.48 above)* + `शीघ्रफलं भोग्यज्यासङ्गुणितं त्वाद्यजीवया विभजेत्` | Neuter `saṅguṇitam` multiplies the wrong quantity (the correction instead of the daily motion). |
| 1966 print | `शीघ्रफलं भोग्यजीवागुणिता माघजीवया विभजेत्` | Preserves feminine `jīvā` and `guṇitām` (with slip `māgha` for `ādya`). |
| Restored (from 1497 MS; MS ends `भजेत्`) | `शीघ्रफलभोग्यजीवासङ्गुणितामाद्यजीवया विभजेत्` | Feminine `saṅguṇitām` agrees with daily motion (`bhukti`, `2.42`), matches Dvivedin's commentary (p. 40), and gives the exact derivative. |

The translator's objection on `2.43` triggered the check that uncovered 462 unweighed manuscript readings. Setsuro Ikeyama had restored the same text long before, in 2003, from five manuscripts with Pṛthūdaka's commentary (*SCIAMVS* 4, pp. 233–252); we learned of his article on 29 December 2026.

### 3. A typing slip caught against the page scan (`5.3`)

| Source | Reading in `5.3b` | Outcome |
|---|---|---|
| Typed copy of 1902 | `तच्छङ्कस्तच्चरप्राणैः` | Non-word stem `śaṅka`; identical rhythm, so meter could not catch it. |
| 1902 page scan & 1497 MS | `तच्छङ्कुस्तच्चरप्राणैः` | Clear *u*-vowel sign (`śaṅku` = gnomon; echoed by 1966 `छंकुस्तच्चर`). |

### 4. Sense and contrast restored (`11.50`)

| Witness | Reading in `11.50a` | Meaning |
|---|---|---|
| 1902 print | `श्रीषेणेन गृहीत्वा रक्षोच्चयरोमकः कृतः कन्था` | Dvivedin glossed `rakṣoccaya` as "heap of ashes". |
| Restored (adopting `ratnoccaya` from 1497 MS & 1966) | `श्रीषेणेन गृहीत्वा रत्नोच्चयरोमकः कृतः कन्था` | **`ratnoccaya`** = "heap of jewels" turned into a patchwork rag (`kanthā`; raw MS & 1966 insert an extra unmetrical `candra` before it). |

### 5. Replacing an editor's reconstruction with Brahmagupta's verse (`18.70`)

| Witness | Full verse `18.70` | Status |
|---|---|---|
| 1902 print | `वर्गच्छिन्ने गुणके प्रथमं तन्मूलभाजितं भवति । वर्गच्छिन्ने क्षेपे तत्पदगुणिते तदा मूले` | Dvivedin noted (p. 340) that his MSS lacked this verse and he composed this Sanskrit from Colebrooke's 1817 English. |
| Restored (from 1497 MS, echoed by garbled 1966) | `गुणके वर्गच्छिन्ने छेदपदेनोद्धृतं पदं प्रथमम् । वर्गच्छिन्ने क्षेपे तन्मूले छेदपदगुणिते` | Brahmagupta's authentic *āryā* verse recovered (as also in `18.98`). |

### 6. Five print slips in one closing verse (`20.19`)

| Witness | Full verse `20.19` | Errors / restorations |
|---|---|---|
| 1902 print | `गुरुषष्ट्येकानिघटीद्विगुणान्येकांगुलानि संख्या स्यात् । द्राविंशतिरार्याणां छन्दश्चित्युत्तरोऽध्यायः` | Five slips: `nighaṭī`/`vighaṭī` (*n*/*v*), `nyekā`/`vyekā` (*n*/*v*), `syāt`/`adhvā`, `ṣaṣṭyekā`/`ṣaṣṭyaikā`, and `drāviṃśati` (misprint for `dvāviṃśati`, 22) for `viṃśati` (20). |
| Restored (from 1497 MS & 1966) | `गुरुषष्ट्यैका विघटी द्विगुणा व्येकाङ्गुलानि संख्याध्वा । विंशतिरार्या विंशश्छन्दश्चित्युत्तरोऽध्यायः` | Restores `60 heavy syllables = 1 vighaṭī`, writing space `2S - 1` digits (`saṅkhyādhvā`), and **20** *āryā* verses in chapter **20**. |

---

## 4. What Went Wrong, Plainly

1. **462 manuscript readings sat unweighed** until the translator's question on `2.43` brought them to light; weighing them later yielded 41 improvements (`11.50`, `18.70`, etc.).
2. **A reading was once quoted from memory:** during sample review of `1.2`, Claude Opus 5.6 (at effort max) cited `khilībhūtam` (the 1966 variant) from memory while our actual file `text.json` read `ślathībhūtam` (1902). Catching it reinforced a strict rule: always read the text file, never quote from memory.
3. **Typing and editorial slips passed early checks:** our typing of 1902 slipped in `5.3` (`śaṅka` for `śaṅku`), `14.10` (`sve` for `khe`), and `18.47` (`tryūnam` for `dvyūnam`), and the print corruptions of `20.19` stayed in `text.json` until the 33-verse sample check by Claude Opus 5.6 (at effort max) exposed them.
4. **An inline numeral in `16.31` originally contradicted the verse's own words:** 1902 printed `5 | 12 | 12 | 53` where the Sanskrit words state `5 | 22 | 12 | 53` (Moon's motion in 177 days, verified by calculation); flagged during audit and corrected in `edit.tsv` and `text.json`.
5. **Terminology alignment flattened a metaphor:** unifying English terms across 39 parts accidentally turned *jyotiścakra*, *bhacakra*, and *uḍucakra* ("wheel of lights", "wheel of the stars") into "circle". Sample review by Claude Opus 5.6 (at effort max) caught the drift and restored "wheel" everywhere the wheel image was meant.
6. **Four verses still break meter:** `8.4` (`29 + 27` in all three witnesses) and `D.31`, `D.60a` (`30 + 26`), `D.71` (Chapter D lacks the 1497 manuscript). We did not invent conjectures to force them.
7. **Blind-test errors in Chapter 20:** against Montelle's 2026 summary of the Adyar commentaries, our blind restoration missed `20.9` (*uddiṣṭa*, grouped with *naṣṭa*) and mis-grouped `20.7` under *naṣṭa* in the summary section of `RESTORED.md`.
8. **Dvivedin's commentary was not read from beginning to end until 29 December 2026.** Thirteen fresh readers (Claude Opus 5.6 at effort high) then compared every verse with it; 52 planted mistakes were all found. In a number of verses he, or Pṛthūdaka whom he quotes, had understood what we had not, among them `3.47`, `7.1`, `11.27`, `11.57`, `12.32`, `12.44`, `12.62`, `15.29`, `17.9`, `18.16`, `18.17`, `18.56`, and `18.75`. The English of 75 verses was changed, 187 notes were added or changed, and 7 readings of the text.
9. **Earlier translations and studies were looked for too late.** Colebrooke (1817) had been used only for eight passages, and Ikeyama (2003), Sarma (1987), and Peng Lü (2017) were not known to us. They were read or named only after the moderators of Hexagon had pointed to Lü's dissertation; Appendix 6 lists them.

---

## 5. What Stays Open

Across all 1,099 translated verses, **32** places remain marked as open `doubt` notes in the 39 translation files:

- **Missing witnesses or corruption across all witnesses (7):** `6.9`, `6.10` (absent in 1497 MS), `10.45`, `16.12`, `18.18` (1902 only), `D.9` (*gīti* meter and uncertain constant, no MS), `D.60a` (corrupt 26-mora second half in 1966, absent in 1902 and MS).
- **Chapter 20 prosody rules lacking published commentary (6):** `20.1`, `20.3`, `20.6`, `20.7`, `20.10`, `20.11` (see the Chapter 20 appendix).
- **Rare or unexplained ancient technical terms (4):** `12.32` (*sapāṭā*), `12.49` (*vidāru*), `16.34` and `16.42` (*trapuvarta*).
- **Compressed syntax or omitted words (10):** `1.60` (unstated *bīja* sign), `10.16`, `10.27`, `16.7` (*parilikhyāikyam*), `22.12`, `22.13`, `22.14`, `22.42`, `24.9`, `24.11`.
- **Anomalous grammar, meter, or wording in all witnesses (5):** `9.8` (the last words), `18.8b` (neuter *ghātam*), `22.18` (*upagīti* vs. rubbed MS line), `22.38` (*gṛhāntarakam*), `22.47` (unclear referent of *anyaḥ*).

Every open verse stays marked rather than smoothed over. Readers who know Sanskrit, Indian astronomy, or prosody—especially anyone with access to other manuscripts or commentaries—are invited to inspect the edit logs and submit corrections on GitHub.
