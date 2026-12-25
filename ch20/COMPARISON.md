# Brahmagupta, *Brāhmasphuṭasiddhānta* Chapter 20: Blind Restoration vs. Montelle (2026)

## 1. Blind-Test Provenance and Verification

Before Clemency Montelle's ICM 2026 survey paper ("Counting on the Past: The Birth of Combinatorics in Classical India", *Proceedings of the International Congress of Mathematicians 2026*, Vol. 7, pp. 609–625, doi:10.1137/25M180634X, CC BY 4.0) was opened, the blind restoration `RESTORED.md` and its companion verification program `check.py` were completed by Gemini 4 Neon (extra high effort) from three textual witnesses—the 1902 Benares print (Sudhākara Dvivedin), the 1966 critical print (single readings only), and a Devanāgarī manuscript dated saṃvat 1554 (1497 CE)—together with classical Sanskrit prosody and arithmetic treatises (Piṅgala with Halāyudha, Kedāra with Sulhaṇa, Virahāṅka, Jayadeva, Jayakīrti, Hemacandra, Bhāskara II, Nārāyaṇa Paṇḍita, Bharata, and *Agni Purāṇa*).

Both files were fingerprinted with SHA-256 and frozen in our local log at **05:08:36 UTC, 25 December 2026** before Montelle (2026) was provided:

- `RESTORED.md`: SHA-256 `e38f3b2e926687d20d8a471ae47e76a716dbda55b4cafed6c4b7323c26d89888`
- `check.py`: SHA-256 `9dfcad1140bfc2b443896d09f9b80566d105305f33d0fb1834810559c75ae792`

`RESTORED.md` and `check.py` remain completely unchanged. Every refinement, correction, and re-examination arising after opening Montelle (2026) is recorded strictly in this document.

### What the Blind Test Does Not Show

- **Training data and publication dates:** Google DeepMind's official Gemini 4 Neon model card ([deepmind.google/models/model-cards/gemini-4-neon](https://deepmind.google/models/model-cards/gemini-4-neon/), published 18 November 2026; [PDF](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf)) states: *"The knowledge cutoff for Gemini 4 Neon is March 2026, though in some domains the model’s knowledge may be less up to date."* Clemency Montelle's ICM 2026 paper ([doi:10.1137/25M180634X](https://doi.org/10.1137/25M180634X)) was published online on **13 July 2026** (CrossRef metadata), four months after that cut-off, and searches of arXiv and OpenAlex found no earlier preprint of either the ICM 2026 paper or the forthcoming Kolachana–Montelle–Plofker–Ramasubramanian study. Nevertheless, because the Adyar manuscript rediscovery dates to 2024 and we cannot audit every conference abstract, talk summary, or post-training source, prior exposure cannot be ruled out with certainty. Three concrete points independently speak against memorization of Montelle (2026): the blind run read *sopa* where Montelle prints *soma*, missed that verse `20.9` is *uddiṣṭa*, and gave no hint of the title *akṣara-yantra* for `20.18`.
- **Al-Bīrūnī's *India* (English, 1888):** Al-Bīrūnī already gives the 4-syllable minimum foot and the 17 two-foot rows for 24-syllable *gāyatrī*. Although we did not open al-Bīrūnī until after freezing `RESTORED.md`, a model can know that material from pre-training. By contrast, `91` (al-Bīrūnī reports an imperfect `78`) and `165` do not appear in al-Bīrūnī.
- **24 syllables is standard *gāyatrī*:** Once the rules of `20.4` and `20.5` are read out of the restored Sanskrit, `91` and `165` follow automatically for 24-syllable *gāyatrī*. The real evidence is recovering the rules from the damaged witnesses, not the numbers by themselves.
- **Checksum and timestamp:** The SHA-256 digests prove that `RESTORED.md` and `check.py` have not changed since they were recorded; the timestamp (`05:08:36 UTC`) comes from our own local log, not an external timestamping authority.
- **Topic tally (`16 / 3 / 1`):** Many chapter topics (*prastāra*, *saṃkhyā*, *naṣṭa*, *uddiṣṭa*, *meru*, *dhvaja*, *mandara*) are named in the Sanskrit text itself, so matching 16 of 20 labels in Table 1 proves far less than matching the rules in `20.4`–`20.5`.

Montelle (2026) reports preliminary findings from a Malayalam-script palm-leaf manuscript at the Adyar Library, Chennai, rediscovered in 2024 by a team led by Aditya Kolachana (IIT Madras) in collaboration with Clemency Montelle, Kim Plofker, and K. Ramasubramanian (with rediscovery and transliteration by B. Balaji and Abhijith Sreekumar). That manuscript preserves Pṛthūdakasvāmin's commentary on Chapters 16–20 (and parts of Chapter 23) together with a second, anonymous commentary on Chapter 20, both of which were previously unknown in published scholarship. Montelle (2026) presents:
1. Table 1 (p. 615): the topic distribution of all 20 verses (19 in Dvivedin 1902, 20 in the Malayalam manuscript), divided into *Vaidika* (vv. 1–10) and *Laukika* (vv. 11–20);
2. an English translation of Verse 1 (p. 615);
3. the commentators' worked examples for the 24-syllable *gāyatrī* meter across 2, 3, and 4 feet (*pādas*), covering the initial setup, the *prastāra* tables, the additive counts, and the multiplicative binomial formulas (pp. 615–619); and
4. a comparative discussion of al-Bīrūnī's *India* Chapter XIII (pp. 619–624).

Montelle (2026) does not yet publish the Sanskrit text of the Adyar manuscript or the commentaries' worked examples for verses 6–19(20); those are reserved for the team's forthcoming study (Kolachana, Montelle, Plofker, and Ramasubramanian, *New insights into the chapter on Sanskrit prosody (chandas) in the 628 Brāhmasphuṭasiddhānta of Brahmagupta*). Accordingly, where Montelle (2026) gives only a topic name in Table 1, our comparison records whether the topic matches while keeping the detailed rule explicitly open to confirmation from the Adyar commentaries.

---

## 2. Summary Table (All 20 Verses)

Numbering follows our text (`20.1`–`20.14`, `20.14a`, `20.15`–`20.19`), matching the 1902 print with the missing verse restored as `20.14a`. In the 1497 manuscript, the 1966 print, and the Adyar Malayalam manuscript (bracketed in Montelle's Table 1), the chapter has 20 sequentially numbered verses (`1`–`20`), matching the colophon in `20.19(20)`.

| Our v. | MS / Adyar v. | Montelle (2026) Table 1 & pp. 615–619 | Blind `RESTORED.md` (frozen) | Verdict | Key point & correction to first comparison |
|---|---|---|---|---|---|
| `20.1` | `1` | Vedic meter conventions; translation of v. 1 (p. 615): *ṛk* meter, *soma*, 4-syllable minimum feet, last increased by remainder | `probable`: 4-syllable feet + remainder in last (proved); four classes + *sopa* (open) | **same core; 3 wording/parsing differences** | Beyond *soma* vs. *sopa* (re-verified as clear *sopāḥ* on 1497 MS), `20.1` also differs on *prāgvat* ("as before") vs. "first and last", and on four class names vs. descriptive phrasing in `20.1a`. |
| `20.2` | `2` | *prastāra* (vv. 2–3); 2-pāda `4 20` to `20 4` (17 rows), 3-pāda `4 4 16` to `16 4 4` (91 rows), 4-pāda `4 4 4 12` to `12 4 4 4` (165 rows) | `probable`: 2-pāda `+1` / `-1` swap (proved); odd/even direct & reverse increments (open) | **same** | Exact match on the 2-pāda sweep (`4 20` → `20 4`). |
| `20.3` | `3` | *prastāra* (vv. 2–3) | `open`: *prastāra* incrementing 2nd+ feet (`द्व्याद्यान्`) and *yavamadhya*; rule open | **same subject** | Our guess (recursively incrementing 2nd+ feet) aligns with the 3- and 4-pāda tables on pp. 616–618; *sopa* and *yavamadhya* remain open. |
| `20.4` | `4` | *saṃkhyā*; commentators' sums `13+12+…+1 = 91` (3-pāda) and `45+36+…+1 = 165` (4-pāda) | `proved by calculation`: additive upward cumulative sums from `A - 3`; explicitly worked on *gāyatrī* $N=24$ for $p=3$ (`91`) and $p=4$ (`165`) | **same rule and numbers** | Independent exact match of both algorithm and *gāyatrī* counts (`91`, `165`); 2-pāda rule (`A - 3`, tested on $N=11$) evaluates to `17` at $N=24$. |
| `20.5` | `5` | *saṃkhyā* (alternative); commentators compute `17/1 = 17`, `(13×14)/(1×2) = 91`, `(9×10×11)/(1×2×3) = 165` (p. 618) | `proved by calculation`: $\binom{g+p-2}{p-1}$, explicitly writing out `(9×10×11)/(1×2×3) = 165` for $N=24, p=4$ (and verifying `91` for $N=24, p=3$ in `check.py`; `(24, 2)` was not included in the test list) | **same rule and numbers** | Strongest confirmation of the blind test: identical formula, identical 24-syllable *gāyatrī* example (`91` and `9×10×11/(1×2×3) = 165`), and the same formula gives `17/1 = 17` for $p=2$. Correction to `COMPARISON_FIRST.md`: `17` (`(24, 2)`) was not itself written out in frozen `RESTORED.md`/`check.py`. |
| `20.6` | `6` | *prastāra* | `probable`: middle/upper foot index `(p+1)/2` or `p/2`, plus writing space *adhvā* = `2S - 1` *aṅgula*s | **partly** | Table 1 lists `prastāra`, yet 1497 MS clearly reads `अध्वा द्विगुणा व्येकाङ्गुलानि` (writing space in finger-widths, matching `20.19`). Only the commentaries can resolve how `20.6a` and `20.6b` fit together. |
| `20.7` | `7` | *prastāra* (alternative) | `open`: middle/symmetric construction (correctly described under v. 7, but **mis-grouped** into the *naṣṭa* block `20.7–20.10a` in `RESTORED.md` Section 2) | **partly (mis-grouped in Sec. 2)** | Correction to first comparison: explicitly flag our blind structural mistake of placing `20.7` under *naṣṭa* in `RESTORED.md` Section 2. |
| `20.8` | `8` | *naṣṭa* | `probable`: *naṣṭa* by downward subtraction down the simplex column (`first foot - 3`) | **same subject; rule awaits commentary** | Subject is named in Sanskrit (`नष्टे`); our verified algorithm awaits comparison with the commentaries. |
| `20.9` | `9` | *uddiṣṭa* | `open`: halving middle counts and splitting even/odd counts; **grouped under *naṣṭa*, not recognized as *uddiṣṭa*** | **missed** | Clear blind-test miss: lacking the word *uddiṣṭa*, we attached `20.9` to `20.8` (*naṣṭa*). Re-examined as *uddiṣṭa* in Section 3 below. |
| `20.10` | `10` | *uddiṣṭa* (alternative) | `open`: `20.10a` (*sopa* parity) open; `20.10b` (`दृष्टे`) solved as *uddiṣṭa* inverse of `20.8` | **same subject** | Table 1 confirms both `20.9` and `20.10` are *uddiṣṭa*. |
| `20.11` | `11` | *saṃkhyā* (Laukika) | `probable`: counts of *sama*, *dalasama*, *viṣama*, and unequal-footed meters | **same** | Subject and gross/net formulas match; exact parse of `20.11b` remains `probable`. |
| `20.12` | `12` | *prastāra* (Laukika) | `proved by calculation`: base-$K$ *prastāra* omitting equal / equal-half meters | **same** | Restored missing word `कल्प` (`आद्यकल्पः`) from 1497 MS and 1966. |
| `20.13` | `13` | *naṣṭa* (Laukika) | `probable`: `नष्टे` = **feet → serial number** (mixed-radix multiplication + equal-meter reduction) | **same name; direction reversed vs. Piṅgala/Halāyudha** | **Meter rules out a copyist swap (Sec. 3):** `नष्टे` (4 morae) cannot be swapped with `उद्दिष्टे` (6 morae). Under our reading of the multiplying rule, Brahmagupta attaches `naṣṭa` to feet → number. |
| `20.14` | `14` | *uddiṣṭa* (Laukika) | `proved by calculation`: `उद्दिष्टे` = **serial number → feet** (repeated division by $K$ + reduced-to-full shift) | **same name; direction reversed vs. Piṅgala/Halāyudha** | **Meter rules out a copyist swap (Sec. 3):** `उद्दिष्टे` (6 morae) stands on the dividing rule (number → feet), opposite to Janāśraya/Virahāṅka/Halāyudha/Kedāra/Montelle p. 612 definitions. |
| `20.14a` | `15` | *lagakriyā* (Table 1 `15`) | `probable`: convolution for *yavamadhya* + odd-cell reduction for *dalasama*/*viṣama* | **same** | 1902 spliced `20.14a`a onto `20.15`b; 1497 MS, 1966, and Adyar MS all preserve both verses (`15` and `16`). |
| `20.15` | `16` | *lagakriyā* (alternative; Table 1 `(16)`) | `proved by calculation`: *Meru* (Pascal's triangle) computed multiplicatively + odd-cell reduction | **same** | First half `द्व्याद्याः कोष्ठकवृद्ध्या` restored from 1497 MS and 1966. |
| `20.16` | `17` | *dhvaja-yantra* ("require further study") | `proved by calculation`: **first serial numbers** in the *prastāra* for each light-syllable count | **same subject; blind test offers explicit rule** | Derived via 1902's `ऽनन्तराद्विरूपोऽधः` (`anantarāt virūpaḥ adhaḥ`); verified 100% by brute force. |
| `20.17` | `18` | *mandara-yantra* ("require further study") | `probable`: **last serial numbers** in the *prastāra* for each light-syllable count | **same subject; blind test offers explicit rule** | Mirror-paired with *dhvaja*; relies on conjecture `संशुद्धैर्` and implicit pre-square steps (`2, 4, …, H/2`). |
| `20.18` | `19` | *akṣara-yantra* ("require further study") | `probable`: additive suffix-sum triangle for binomial coefficients | **partly** | Table 1's newly revealed title `akṣara-yantra` suggests a syllable-count (*akṣara*) diagram or grid beyond plain binomial rows. |
| `20.19` | `20` | *adhvan* | `proved by calculation`: 60 heavy syllables = 1 *vighaṭī*, writing space = `2S - 1` digits (`संख्याध्वा`), 20 āryā verses | **same** | Restores `षष्ट्यैका`, `विघटी`, `द्विगुणा व्येका`, `संख्याध्वा`, and verse count `20` from 1497 MS and 1966. |

**Overall tally (20 verses):**
- **16 same** (`1`, `2`, `3`, `4`, `5`, `8`, `10`, `11`, `12`, `13`, `14`, `14a`, `15`, `16`, `17`, `19`) — of which **verses `1` (core), `2a`, `4`, and `5`** match Montelle (2026)'s published rules and worked numbers directly, while **verses `3`, `8`, `10`, `11`, `12`, `13`, `14`, `14a`, `15`, `16`, `17`, `19`** match Table 1's topic names (many explicitly named in the Sanskrit itself) and await publication of the Adyar commentaries for full rule-level comparison.
- **3 partly** (`6`, `7`, `18`), including our explicit Section 2 mis-grouping of `20.7` under *naṣṭa*.
- **1 missed** (`9`, not recognized as *uddiṣṭa*).

The first comparison (`COMPARISON_FIRST.md`) was substantially accurate in its 16 / 3 / 1 tally and in identifying verses `1`, `4`, and `5` as the substantive test. Five refinements to `COMPARISON_FIRST.md` emerge from detailed verification:
1. On **verse `20.1`**, there are three divergences from Montelle's translation, not just *soma* vs. *sopa*.
2. On **verses `20.4` and `20.5`**, `COMPARISON_FIRST.md` stated that our verse 5 gave `17, 91, 165` for 24 syllables. Strictly speaking, frozen `RESTORED.md` and `check.py` explicitly worked 24-syllable *gāyatrī* for **$p = 3$ (`91`)** and **$p = 4$ (`9×10×11/(1×2×3) = 165`)** only (`check.py` tested `(11, 2)`, `(15, 3)`, `(19, 4)`, `(24, 3)`, `(24, 4)`, `(25, 5)`, omitting `(24, 2)`). Our restored 2-pāda rule (`A - 3` / $g/1$) evaluates immediately to `17` (`17/1`) at $N = 24, p = 2$, but `17` itself does not appear inside the frozen files.
3. On **verse `20.7`**, `RESTORED.md` Section 2 actually misclassified `20.7` into the *naṣṭa* group (`20.7–20.10a`), even though the verse entry itself correctly described a middle-value construction.
4. On **verses `20.13` and `20.14`**, the reversal of *naṣṭa* and *uddiṣṭa* relative to Piṅgala/Halāyudha is not a simple exchange of the two words by a copyist: each fits the meter only in its own verse. If our reading of the two rules is right, Brahmagupta himself used the names this way round.
5. On **verses `20.14a` and `20.15`**, Dvivedin 1902 did not simply omit verse `16`; it spliced the first half of MS v. `15` (`20.14a`) onto the second half of MS v. `16` (`20.15`), so Table 1's `15` and `(16)` correspond directly to our `20.14a` and `20.15`.

---

## 3. Detailed Verse-by-Verse Investigation

### Verse `20.1`: Re-examination of `सोपाः` vs. `सोमाः` and Three Divergences

Montelle (2026, p. 615; Clemency Montelle, *"Counting on the Past: The Birth of Combinatorics in Classical India"*, *Proc. ICM 2026*, Vol. 7, pp. 609–625, [doi:10.1137/25M180634X](https://doi.org/10.1137/25M180634X), © 2026 International Mathematical Union, published by SIAM under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) translates verse 1 (with editorial brackets):
> "The *ṛk* [Vedic] meter is a succession [of] two [groups] of collected [syllables], in unequal [or] equal [amounts]. The Soma [meters have] first and last *pādas* [that are] quadruples [of syllables]. The last is increased by the remainder."

Comparing this against our frozen restoration (`ऋग्वर्गः पर्यायः समूहयोगावयुक्षु युग्मेषु । सोपाः प्राग्वत् पादाश्चतुष्ककाः शेषयुक्तोऽन्त्यः ॥`) shows three specific points for comparison with the Adyar manuscript:

1. **`सोपाः` vs. `सोमाः` (paleographic re-check of the 1497 manuscript):**
   Re-inspecting folio 50 recto, line 10 of the 1497 manuscript at 2× magnification shows the entire verse opening on one crisp line: `रिग्वर्गः पर्यायः समूहयोगावयुकु युग्मेषु । सोपाः प्राग्वत्पादाश्चतु...` (matching `RESTORED.md`'s transcription; the stacked conjunct before `युग्मेषु` can be read `कु` or compressed `क्क्षु`). Directly on that same line, every **`म`** (`मेकोन`, `समूह`, `युग्मेषु`) is written with a clear **closed triangular loop** at the lower left, whereas every **`प`** (`पर्यायः`, **`सोपाः`**, `प्राग्वत्पादा`) is written as a crisp **open cup** with no lower-left loop. Re-inspecting the two later occurrences on folio 50 verso confirms the exact same open-cup **`प`** in **`सोपेष्वधिकेषु`** (`20.3`, line 2, directly beneath looped `म` in `असमयुजः`) and **`सोपात्`** (`20.10`, line 10, directly beneath looped `म` in `समसंक्षा` and beside `विषमायां`).
   Moreover, the 1902 print's `सो याः` (`20.1`) and the 1966 print's `सोयेष्ट` (`20.3`) exhibit the routine Devanāgarī `प`/`य` confusion, confirming that the entire Northern Devanāgarī hyparchetype had **`प` (*sopa-*)**, not `म` (*soma-*), in all three verses (`20.1`, `20.3`, `20.10`).
   At the same time, *pa* and *ma* are easily confused in both Devanāgarī (`प`/`म`) and Malayalam (`പ`/`മ`) script, and both `सोपाः` and `सोमाः` scan identically as `arya (30, 27)`. Notably, Montelle (2026, p. 615) remarks: *"While there is still speculation about the exact intention of invoking the term soma as a metrical pattern..."* Comparing how Pṛthūdaka and the anonymous commentator spell and gloss this word across all three occurrences (`20.1`, `20.3`, `20.10`) will decisively settle whether Brahmagupta wrote *sopa* (perhaps `sa + upa`) or *soma*.

2. **`प्राग्वत् पादाश्चतुष्ककाः` vs. "first and last *pādas* [that are] quadruples":**
   All three of our witnesses read `प्राग्वत्` ("as before"; 1902 adds dittographic `प्राप्तादाश्`, whereas 1497 MS and 1966 read clean `प्राग्वत्पादाश्चतुष्ककाः`). Montelle's translation "first and last *pādas*" suggests either a variant reading in the Adyar manuscript (such as `प्रागन्त-`) or an explanatory gloss by the commentators for the 2-pāda opening case (`4, 20`), since on p. 616 the commentators allocate 4 syllables to *every* foot in 3- and 4-pāda meters (`4, 4, 16` and `4, 4, 4, 12`).

3. **Four class names vs. descriptive clause in `20.1a`:**
   Our blind reading took `varga, paryāya, samūha, yoga` as four named classes (prompted by `वर्गादिषु` in `20.2`, `वर्गादिरभीष्टान्तः` in `20.3`, and `वर्गाद्यानां` in `20.5`, literally "the *varga* and the rest"), whereas Montelle parses `ṛgvargaḥ` as "the *ṛk* meter", `paryāyaḥ` as "a succession", and `samūhayogau` as "two groups of collected syllables". The presence of `वर्गादि-` ("beginning with *varga*") in verses `2`, `3`, and `5` remains a strong grammatical clue favoring a technical list beginning with *varga*, which the commentaries will clarify.

---

### Verses `20.2` and `20.3`: *Prastāra* of Vedic Meters

Montelle (2026, pp. 616–618) summarizes the commentators' *prastāra* tables for 24-syllable *gāyatrī*:
- **2-pāda:** start with `(4, 20)`, add 1 to foot 1 and subtract 1 from foot 2 until `(20, 4)` → **17 rows**. This matches our blind restoration of `20.2a` (`एकैकयुतविहीनावाद्यन्तौ तद्विपर्ययो यावत्`) word for word, including our choice of MS/1966 `एकैक` over 1902's `एकादि`.
- **3-pāda:** start with `(4, 4, 16)`; increase the middle foot by 1 and decrease the last by 1 until `(4, 16, 4)` (13 rows); then increment the first foot to `5` (`(5, 4, 15)` to `(5, 15, 4)`, 12 rows; note a minor typographical slip `5 8 13` for `5 8 11` in row 5 of the `5`-block on p. 617 of Montelle's paper), and so on down to `(16, 4, 4)` (1 row) → $13 + 12 + \dots + 1 = 91$ rows.
- **4-pāda:** start with `(4, 4, 4, 12)`, running the 3-pāda pattern on the last three feet (`45` rows), then `(5, 4, 4, 11)` (`36` rows), …, `(12, 4, 4, 4)` (`1` row) → $45 + 36 + \dots + 1 = 165$ rows.

This confirms our blind `20.3` guess—that `एकैकेन द्व्याद्यान्` (restoring the accusative plural `-ān` from the `न` preserved in both 1497 MS `द्वाद्यान` and 1966 `द्वाद्या न`, governed by `वर्धयेत्` in `20.2b`) extends the 2-foot sweep to $p \ge 3$ feet by incrementing the second and subsequent feet by 1. However, Montelle (2026) does not yet discuss `वर्गादिष्वसमयुजः क्रमोत्क्रमात्` (`20.2b`), `सोपेष्वधिकेषु तत्प्रतिष्ठेषु` (`20.3a`), or `यवमध्यः` (`20.3b`), so those specific phrases remain open until the commentaries are published.

---

### Verses `20.4` and `20.5`: *Saṃkhyā* (Additive and Multiplicative)

These two verses provide the strongest independent confirmation of the blind restoration:
- **`20.4` (additive *saṃkhyā*):** Restoring `त्र्यूनोऽन्त्यो` and `ताश्चाधोऽधो व्येकाः` from the 1497 manuscript yielded the exact rule: the 2-pāda count is $A - 3$ (`17` for `4, 20`); for 3-pāda, write $A - 3$ down to $1$ (`13, 12, …, 1`) and sum upward (`91`); repeat upward cumulative sums (`1, 3, 6, …, 45`) for 4-pāda (`165`). Montelle (2026, pp. 617–618) shows the two Adyar commentaries computing literally `13 + 12 + … + 1 = 91` and `45 + 36 + 28 + 21 + 15 + 10 + 6 + 3 + 1 = 165`. In our frozen files, `check.py` computes those exact columns and sums for `(24, 3)` → `91` and `(24, 4)` → `165` (while `RESTORED.md` states `91` and `165` directly without writing out the intermediate summands).
- **`20.5` (multiplicative *saṃkhyā*):** Restoring `रूपाद्युद्धृतघाते` from the 1497 manuscript and 1966 yielded the exact product formula $\frac{g(g+1)\cdots(g+p-2)}{1 \cdot 2 \cdots (p-1)}$ with $g = A - 3 = N - 4p + 1$. In Montelle (2026, p. 618), the commentaries work out 24-syllable *gāyatrī* explicitly as:
  $$\text{2-pāda} = \frac{17}{1} = 17, \qquad \text{3-pāda} = \frac{13 \times 14}{1 \times 2} = 91, \qquad \text{4-pāda} = \frac{9 \times 10 \times 11}{1 \times 2 \times 3} = 165.$$
  Our frozen `RESTORED.md` explicitly writes out the 4-pāda *gāyatrī* calculation $N = 24, p = 4 \implies g = 9$: $\frac{9 \cdot 10 \cdot 11}{1 \cdot 2 \cdot 3} = 165$, and `check.py` verifies both `(24, 3) → 91` and `(24, 4) → 165` by the exact same multiplicative routine. Our frozen test list did not include `(24, 2)` (it tested `(11, 2)` → `4`), though applying the same restored rule to `(24, 2)` gives $g/1 = 17/1 = 17$.

---

### Verses `20.6` and `20.7`: Second *Prastāra* Pair

Montelle's Table 1 assigns both `20.6` (`prastāra`) and `20.7` (`prastāra (alternative)`) to *prastāra*:
- **On `20.6` (`partly`):** Our blind restoration correctly recognized that `20.6a` (`रूपाधिकपादार्धे विषमेषूर्ध्वः समेषु पादार्धे`) locates the upper/middle foot at $(p+1)/2$ for odd $p$ and $p/2$ for even $p$, while reading `20.6b` directly from the 1497 manuscript (`अध्वा द्विगुणा व्येकाङ्गुलान्यधस्तस्य सर्वेषाम्`, echoed by 1966 `आघा द्विगुणा व्येकांगुलान्य...`) as the writing space *adhvā* $= 2S - 1$ finger-widths (*aṅgula*s), matching `20.19` (`द्विगुणा व्येकाङ्गुलानि संख्याध्वा`). Because all three of our witnesses preserve `व्येकाङ्गुलानि` ("minus 1 *aṅgula*s"), `20.6b` genuinely uses the standard *adhvan* phrase; whether Table 1 classified the whole verse as *prastāra* on account of `20.6a` (setting up a centered/*yavamadhya* layout before giving its width/height in `20.6b`), or because the Adyar manuscript reads `20.6b` differently, must be checked in the commentaries.
- **On `20.7` (`partly`, correcting our Section 2 grouping):** In `RESTORED.md` Section 3 (under v. `20.7`), we rightly described `20.7` as a symmetry/middle-value construction splitting an even list into direct and reverse halves and removing 1 from the middle in an odd list—which fits `prastāra (alternative)` well. However, in `RESTORED.md` Section 2 ("Two-part structure"), we mistakenly grouped `20.7` into the *naṣṭa* section (`20.7–20.10a`). Montelle's Table 1 shows that *naṣṭa* begins at `20.8`, not `20.7`.

---

### Verse `20.8`: *Naṣṭa* (Vaidika)

Table 1 labels `20.8` `naṣṭa`, matching the explicit word `नष्टे` at the end of the verse. Following our blind comparison, a fresh-context red-team reviewer (Gemini 4 Neon at extra high effort) tested **both** mathematical directions on the `20.4` simplex table and attempted to refute the reversed-name hypothesis:

- **Classical direction (serial number → feet, as verified in frozen `RESTORED.md`):** Subtract the column entries of `20.4` downward while remaining $s > c_i$; the 1-based stopping row gives $a_1 - 3$, and recursing recovers the full foot partition (100% verified across all test cases). Its main philological strength is clause order (`abhyadhiko viśodhitaś cādhaḥ` in half 1 precedes `saṃkhyaikyaṃ ... prathamas trirahito naṣṭe` in half 2); its weaknesses are calling a stopping row index `saṃkhyaikyam` ("sum of counts") and stopping at $a_1 - 3$ after subtracting $a_1 - 4$ rows.
- **Reversed direction (feet → serial number, parallel to `20.13`):** Take `saṃkhyaikyam` = the sum of the first `a_1 - 3` counts (`yādṛk prathamas trirahitaḥ`, the `yad`-clause stating the given foot), which gives the end of block $a_1$, and subtract the surplus entries standing below (`abhyadhiko viśodhitaś cādhaḥ`, exact Part I analogue of `svādhasthona` in `20.13a`)—verified 100% across all 7 test tables `(11,2)` through `(25,5)` (and over 4,666 rows by independent check). This reading better explains `saṃkhyaikyam` ("sum of counts"), the exact count `a_1 - 3` (inclusive prefix sum overshooting by the rows below), the `yad`-clause holding the known quantity, and passive `abhyadhiko viśodhitaḥ`.
- **Unresolved gap for both readings:** Neither reading yet explains `सैकक्रमतुल्याद्यैर्न्यासः` (`20.8a`), whose wording echoes the undeciphered `20.7a` (`क्रमपादैर्व्यस्ततुल्यपादाद्यैः`). Thus `20.8` works mathematically in both directions; the reversed reading is philologically favored alongside `20.10b` and `20.13`–`20.14`, but the classical reading cannot be refuted on `20.8` alone until the Adyar commentaries are published.

---

### Verse `20.9` (Missed in Blind Test): Re-examination as *Uddiṣṭa*

In the blind test, we missed the subject of `20.9`. Because `20.9` contains neither *naṣṭa* nor *uddiṣṭa*/*dṛṣṭa* and stands immediately after `20.8` (`नष्टे`), we took it to be a continuation of *naṣṭa*. Montelle's Table 1 reveals that **`20.9` is `uddiṣṭa`** and **`20.10` is `uddiṣṭa (alternative)`**.

Re-reading the established Sanskrit of `20.9` as an *uddiṣṭa* procedure:
> माध्यैः कृतैश्च दलितैः समसंख्यायां क्रमोत्क्रमात् क्षेप्यम् ।
> विषमायां व्येकायां दलं क्रमादुत्क्रमात्सैकम् ॥ ९ ॥
> *"With the middle values formed and halved, when the count is even, add [the half] in direct order and in reverse order. When the count is odd, decrease it by 1: [take] the half in direct order, and [the half] plus 1 in reverse order."*

Our fresh-context red-team review confirms two points:
1. **`20.9` is NOT Piṅgala 8.24–25 and supplies no independent evidence for the reversed-direction hypothesis:** It belongs to the Vaidika foot-partition section (`20.1`–`20.10`), contains no *laghu*/*guru* syllables and no iterative halving loop, and subtracts 1 on odd counts (`viṣamāyāṃ vyekāyām`, unlike Piṅgala's `saike g`).
2. **Direct parallel to `20.7` (`prastāra (alternative)`), direction genuinely open:** Verse `20.9` echoes `20.7`'s exact vocabulary (`मध्यैः`/`माध्यैः`, `अर्धहीनैः`/`दलितैः`, `विषमेषु व्येकं`/`विषमायां व्येकायां`, `क्रमोत्क्रमात्`), strongly indicating that `20.9` is the *uddiṣṭa* paired with the middle-split / symmetric *prastāra* of `20.6`–`20.7` (where an even total $S$, e.g. 16, splits as $8$ and $8$, and an odd total $S$, e.g. 17 for 2-pāda *gāyatrī*, splits around the middle row `(12, 12)` into `8` direct and `8 + 1 = 9` reverse). Depending on how the unpublished Adyar commentaries define `20.6`–`20.7`, this even/odd halving could serve either to offset a rank (classical *uddiṣṭa*, feet → number) or to step outward from `mādhyaiḥ` to construct feet (reversed *uddiṣṭa*, number → feet). Its direction and exact rule remain open until the commentaries are published.

---

### Verse `20.10`: *Uddiṣṭa* (Alternative)

Montelle's Table 1 confirms `20.10` as `uddiṣṭa (alternative)`, confirming that `दृष्टे` ("seen/given") stands for `उद्दिष्टे`—a metrically forced substitution, because `दृष्टे` (4 morae) scans as exact `arya (30, 27)` whereas `उद्दिष्टे` (6 morae) breaks the meter (`30 + 28` even with sandhi).

In frozen `RESTORED.md`, we verified `20.10b` (`कल्प्योपचितो [v.l. -ते] दृष्टे प्रथमः शेषाक्षराण्यन्ते`) in the classical *uddiṣṭa* direction (feet → number). However, our fresh-context red-team review shows that **`20.10b` strongly favors the reversed *uddiṣṭa* direction (serial number → feet)**:
- Taking `प्रथमः` (nom. sg.) as the constructed **first foot** (identical to `20.14a` `प्रथमः`), directly modified by 1497 MS's nominative `कल्प्योपचितः` ("built up by the *kalpyas*"), makes **`शेषाक्षराण्यन्ते`** ("the remaining syllables [go] at the end [i.e., in the last foot]") completely literal, directly echoing `20.1b` (`शेषयुक्तोऽन्त्यः`).
- By contrast, the classical feet → number reading must stretch `शेषाक्षराण्यन्ते` into an implicit recursion on the remaining syllables, because adding remaining syllables directly yields wrong ranks.

Because `20.10a` (`समसंख्यायां सोपात् क्रमोत्क्रमाभ्यां तथैव विषमायाम्`) and the exact computational step behind `कल्प्योपचितः/ते` remain open, `20.10b` is strong corroborating evidence for reversed naming across the chapter rather than a standalone proof.

---

### Verses `20.11` and `20.12`: Laukika *Saṃkhyā* and *Prastāra*

Both match Table 1 (`11: saṃkhyā`, `12: prastāra`). Restoring the omitted word `कल्प` (`आद्यकल्पः`) in `20.12a` from the 1497 manuscript and 1966 brings the first half from 26 to 30 morae and yields the exact base-$K$ *prastāra* rule omitting equal and equal-half rows (`वर्गोऽन्योनः`). In `20.11b`, `स्वाद्यवधोऽन्यैः पादैः स्वपरस्य प्राग्वधः सैकैः` remains `probable` pending the commentaries' exact gloss of `स्वपरस्य` and plural `सैकैः`.

---

### Verses `20.13` and `20.14`: Which Way Round Do *Naṣṭa* and *Uddiṣṭa* Go?

Montelle (2026, p. 612) states the classical definitions standard in Bharata, Janāśraya, Virahāṅka, Halāyudha, Kedāra, and Hemacandra:
- ***naṣṭa* ("lost"):** given the **serial number** → find the **metrical pattern**;
- ***uddiṣṭa* ("indicated"):** given the **metrical pattern** → find the **serial number**.

Table 1 (p. 615) accordingly labels verse `13` `naṣṭa` and verse `14` `uddiṣṭa`, following the opening words `नष्टे` (`20.13a`) and `उद्दिष्टे` (`20.14a`).

Yet inspecting the explicit mathematical operations in the Sanskrit verses themselves—tested by an independent fresh-context red-team reader (Gemini 4 Neon at extra high effort) who explicitly tried to refute the reversal—shows the **exact opposite pairing** in `20.13`–`20.14`:
- **Verse `20.13` (opens with `नष्टे`):**
  > नष्टेऽन्त्यात् स्वाधस्थोनकल्पघातोऽर्धतुल्यविषमाणाम् ।
  > व्येकः पृथक् स्ववर्गोद्धृतः फलं तुल्यकल्पानाम् ॥ १३ ॥
  The verse explicitly instructs **Horner-scheme multiplication from the last foot** (`अन्त्यात् स्वाधस्थोनकल्पघातः`): starting from $x = 1$, for each foot from the last to the first multiply by its pattern-count $K_i$ and subtract the patterns standing below it, $x \mapsto x \cdot K_i - (K_i - p_i)$. For single binary syllables ($K_i = 2$, $p \in \{1, 2\}$), this reduces directly to Piṅgala 8.26–27 (double; at a heavy syllable, subtract 1), and across multi-pāda tuples it matches **Hemacandra *Chandonuśāsana* 8.7** (`ādyam antyena hataṃ vyadhastanam`, see Shah 2013, p. 29) and **Virahāṅka 6.39** almost word for word—except that Hemacandra and Virahāṅka teach this multiplying rule under **uddiṣṭa**! Verified 100% in Python across `(4,4)`, `(4,8)`, `(4,4,4,4)`, `(2,4,8,2)` (and across 4,449 rows independently). Its second half (`व्येकः पृथक् स्ववर्गोद्धृतः`) then converts that full-table serial number $M$ into the reduced serial number $m$ by dividing by $H = K$ (`sva`) or $H = K^2$ (`varga`); as noted in `RESTORED.md` and confirmed by our red-team check, a single division of $M - 1$ by $H$ fails by 1 on all cases with $p_1 < p_2$ (50% of entries), whereas two-step division by $H$ or dividing by $H + 1$ has 0 errors, so the exact wording of `20.13b` awaits the Adyar commentaries.
- **Verse `20.14` (opens with `उद्दिष्टे`):**
  > उद्दिष्टे कल्पहृतेऽतीतैः प्रथमः फले सरूपेऽन्यः ।
  > असकृद्वर्गांशयुते सैके वार्धसमविषमाणाम् ॥ १४ ॥
  The verse explicitly instructs **repeated division by the pattern-count** (`कल्पहृते`, `असकृत्`), taking the 1-based remainder (`अतीतैः`) as the first foot (`प्रथमः`) and the quotient plus 1 (`फले सरूपे`) as the next foot (`अन्यः`), after shifting a reduced equal-foot index $m$ upward via $M = m + \lfloor(m-1)/H\rfloor + 1$ (`वर्गांशयुते सैके वा`)—the exact mixed-radix division algorithm that converts a **given serial number into its feet**, matching **Hemacandra 8.5** (`naṣṭāṅke gaṇair hṛte śeṣasaṅkhyo gaṇo deyo ... labdhaṃ saikam`, Shah 2013, p. 26) and **Virahāṅka 6.40**—which teach it under **naṣṭa**!

**The meter rules out a simple exchange of the two words:**
Could a copyist have accidentally swapped the words `नष्टे` and `उद्दिष्टे` between `20.13` and `20.14`? **No.** In Sanskrit āryā prosody:
- `नष्टे` (`naṣ-ṭe`) weighs $2 + 2 = 4$ morae;
- `उद्दिष्टे` (`ud-diṣ-ṭe`) weighs $2 + 2 + 2 = 6$ morae.

Putting `उद्दिष्टे` at the start of `20.13` produces **32 + 27 morae** (2 morae too long), and putting `नष्टे` at the start of `20.14` produces **28 + 27 morae** (2 morae too short). Both verses scan as exact `arya (30, 27)` **only** with `नष्टे` on the multiplying verse (`20.13`) and `उद्दिष्टे` on the dividing verse (`20.14`). If our reading of the two rules is right, Brahmagupta himself used the names this way round:
- `नष्टे [अङ्के]` = "when [the serial number] is lost" (you have the meter and multiply to recover the lost number);
- `उद्दिष्टे [अङ्के]` = "when [the serial number] is specified" (you have the specified number and divide to recover the feet).

**Literature check across older Sanskrit treatises:** We surveyed primary Sanskrit prosody and combinatorics texts to check whether any other author uses *naṣṭa* and *uddiṣṭa* in this reversed sense (directly in Shah 2013 and Weber 1863 for Piṅgala 8.24–27 [unnamed], Bharata *Nāṭyaśāstra* Ch. 15, **Janāśraya *Jānāśrayī* 6.10–15 [c. 600 CE, predating Brahmagupta]**, Virahāṅka 6.30–40 [c. 7th c.], Mahāvīra 5.334½–335, Jayadeva 8.4–7, Halāyudha, *Agni Purāṇa* Ch. 334, Jayakīrti 8.7–8, Kedāra 6.3–4, and Hemacandra 8.4–7; and via secondary literature for al-Bīrūnī, Nārāyaṇa Paṇḍita *Gaṇitakaumudī* Ch. 13, and Śārṅgadeva). **None found:** from Janāśraya (c. 600 CE) onward, every other surveyed Indian treatise uses the classical *vṛtta*-centered convention (*naṣṭa* = number → pattern, *uddiṣṭa* = pattern → number). Brahmagupta's *aṅka*-centered inversion in `20.13`–`20.14` (and likely in `20.8` and `20.10b`, with `20.9` genuinely open) appears to be unique among surveyed sources, making it an especially sharp question for the Adyar commentaries.

---

### Verses `20.14a` and `20.15` (MS / Adyar `15` and `16`): Double *Lagakriyā*

Montelle's Table 1 notes that the Malayalam manuscript has one verse more than Dvivedin's 1902 print here (`15: lagakriyā`, `(16): lagakriyā (alternative)`). Collating Dvivedin 1902 (reproduced in Montelle Fig. 1, p. 613) against the 1497 manuscript and 1966 shows exactly how 1902 lost a verse: 1902's verse `15` spliced the opening words of MS v. `15` (`कल्पेषु पृथक् गुरुलघु...`, our `20.14a`) directly onto the second half of MS v. `16` (`...लघुभिर्मेरुः समादीनाम्`, our `20.15`), dropping the middle two half-verses. All three independent witnesses—the 1497 Devanāgarī manuscript, the 1966 critical print, and the Adyar Malayalam manuscript—preserve both verses (`15` and `16`), bringing the chapter to the exact **20 āryā verses** announced in the colophon (`20.19(20)`).

Both verses align with Table 1's double *lagakriyā*: `20.14a` (`MS 15`) gives convolution for *yavamadhya* meters (`probable`) and odd-cell subtraction for half-equal and unequal meters (`proved`), while `20.15` (`MS 16`) constructs the *Meru* table multiplicatively (`द्व्याद्याः कोष्ठकवृद्ध्या ... एकादिभाजिताः प्राग्वत्`, `proved`).

---

### Verses `20.16`, `20.17`, and `20.18` (MS / Adyar `17`, `18`, `19`): The Three *Yantras*

Montelle's Table 1 names these three verses `dhvaja-yantra` (`16(17)`), `mandara-yantra` (`17(18)`), and `akṣara-yantra` (`18(19)`), noting in the caption (p. 615) that they *"appear to be related to the so-called meru-prastāra (triangle of binomial coefficients) and related combinatorial coefficients but require further study."*

Our blind restoration proposes concrete, computationally verified interpretations for the first two and highlights a new clue on the third:
- **`20.16` (*dhvaja-yantra*, `proved by calculation`):** Retaining 1902's `ऽनन्तराद्विरूपोऽधः` (`anantarāt + virūpaḥ + adhaḥ`, "below each entry, the next entry to its right minus 1", where 1497 MS and 1966 misdivided into `नंतरो द्विरूप...`) yields a two-row banner (*dhvaja*): row 1 is `1, 2, 4, 8, 16, …` (`एकद्विकयोः परतो द्विसंगुणः`, the **first serial numbers** for $0, 1, 2, 3, \dots$ light syllables in equal meters), and row 2 is `1, 3, 7, 15, 31, …` ($2^k - 1$), which after $H$ (`वर्गपराद्योनो`, with $H = K$ for half-equal and $H = K^2$ for unequal) is reduced by its own initial entries `1, 3, 7, …` to yield the exact **first serial numbers** of every light-syllable class in the reduced half-equal and unequal *prastāra*s (e.g., `[1, 3, 7, 15, 30, 60, 120]` for $H = 16$). Every value matches brute-force enumeration 100% in `check.py`.
- **`20.17` (*mandara-yantra*, `probable`):** Mirror-paired with *dhvaja*, our blind restoration interprets *mandara* as the **last serial numbers** in the *prastāra* for each light-syllable count, obtained by halving the total count $S = H(H - 1)$ rightward until exact division stops at $H - 1$ (`लघुसंख्यादौ परतो दलिता ... शुध्यति`, e.g. `240 → 120 → 60 → 30 → 15`) and subtracting `2, 4, …, H/2` before the square and the doubled final quotients `15, 30, 60` (`द्विगुणान्तैः ... वर्गपरैः`) after it, giving `[121, 181, 211, 226, 234, 238, 240]` for $H = 16$ (exact complement of *dhvaja*: $\text{first}(k) + \text{last}(2m - k) = S + 1$). As flagged honestly in `RESTORED.md`, `20.17` relies on the metrical conjecture `संशुद्धैर्` (bridging 1902's 25 morae and MS/1966's 29 morae) and leaves the pre-square step sequence `2, 4, …, H/2` unstated in the compressed Sanskrit, so the Adyar commentaries will be the decisive test of whether *dhvaja* and *mandara* are indeed the first- and last-index tables.
- **`20.18` (*akṣara-yantra*, `partly`):** In `RESTORED.md`, we read `20.18` as an additive suffix-sum triangle generating binomial coefficients (`1, 5, 10, 10, 5, 1` for $n = 5$), while marking it `probable` because `check.py` had to reverse `एकाद्येकोत्तरान्` (`1, 2, …, n`) and did not model `कृत्वाधोऽधः कल्प्यानि` or `प्रस्ताराद्युक्तवदिहाद्यैः`. Table 1's title **`akṣara-yantra`** ("syllable diagram")—not visible in the verse text itself—suggests that the commentators may interpret `20.18` as a diagram tabulating syllable/letter totals across the *prastāra* (analogous to Virahāṅka's *pātāla* or *śālmali* tables) or a letter-indexed *prastāra* grid. This awaits the commentaries.

---

### Verse `20.19` (MS / Adyar `20`): *Adhvan* and Chapter Colophon

Matches Table 1 (`adhvan`). Restoring five corruptions of the 1902 print from the 1497 manuscript and 1966 (`गुरुषष्ट्यैका`, `विघटी`, `द्विगुणा व्येकाङ्गुलानि`, `संख्याध्वा`, and `विंशतिरार्या विंशः`) yields the exact recitation time (`60 heavy syllables = 1 vighaṭī`), the classical writing space (`2S - 1` *aṅgula*s, `संख्याध्वा`, echoing `अध्वा` in `20.6b`), and the exact chapter count (`20 āryā verses` in the 20th chapter).
