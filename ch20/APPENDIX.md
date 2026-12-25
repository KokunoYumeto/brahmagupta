# Appendix: Chapter 20 (*Chandaścityuttarādhyāya*) and the Blind Test

## 1. Context, Prior Scholarship, and the 2024 Adyar Discovery

Chapter 20 of Brahmagupta's *Brāhmasphuṭasiddhānta* (628 CE), titled *Chandaścityuttarādhyāya* ("Supplementary Chapter on the Stack of Meters"), is a compact twenty-verse treatise on prosodic combinatorics placed near the end of a work otherwise devoted to mathematical astronomy and arithmetic. Because no commentary on this chapter was known to modern editors and the printed text was heavily damaged, Sudhākara Dvivedin declined to explain it in his 1902 Benares edition (p. 357), noting that the verses were too corrupt and their ancient notation too obscure, and inviting future scholars who could correct them to publish their results.

In **2024**, a research team led by **Aditya Kolachana** (IIT Madras) in collaboration with **Clemency Montelle**, **Kim Plofker**, and **K. Ramasubramanian**—with rediscovery and transliteration from Malayalam script by **B. Balaji** and **Abhijith Sreekumar** (Centre for Indian Knowledge Systems, IIT Madras)—identified a palm-leaf manuscript at the Adyar Library, Chennai (catalogued earlier by K. V. Sarma) preserving both Pṛthūdakasvāmin's commentary on Chapters 16–20 and a second, anonymous commentary on Chapter 20. Preliminary results from that discovery were published by Clemency Montelle in the *Proceedings of the International Congress of Mathematicians 2026* ("Counting on the Past: The Birth of Combinatorics in Classical India", Vol. 7, pp. 609–625, doi:10.1137/25M180634X), ahead of the team's forthcoming full study (*New insights into the chapter on Sanskrit prosody (chandas) in the 628 Brāhmasphuṭasiddhānta of Brahmagupta*). Their discovery and forthcoming edition of the two commentaries stand at the head of all modern work on this chapter.

### Prior Literature Checked (with Explicit Open/Unopened Status)

Before writing this appendix, we checked the principal historical studies of Indian prosodic combinatorics and record plainly which we opened and which we did not:

- **Opened and read:**
  - **C. Montelle (2026)**, *Proc. ICM 2026*, Vol. 7, pp. 609–625 ([doi:10.1137/25M180634X](https://doi.org/10.1137/25M180634X), © 2026 International Mathematical Union, published by SIAM under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) — opened **only after** our blind restoration was hashed and frozen (Section 2 below).
  - **Al-Bīrūnī, *India*, Chapter XIII** ("On Their Grammatical and Metrical Literature", trans. E. C. Sachau, 1888/1910, Vol. 1, pp. 135–151, esp. pp. 147–150) — opened directly (Project Gutenberg / Internet Archive). Preserves a prose passage attributed to Brahmagupta working out the 24-syllable *gāyatrī* meter in 2 *pādas* (`4 + 20` to `20 + 4`, 17 rows) and 3 *pādas* (`4 + 4 + 16`, 13 rows in the first slice, followed by an imperfect sixfold permutation yielding 78 instead of 91), with al-Bīrūnī's candid remark that he saw only a single leaf. As Montelle (2026, pp. 621–624) shows, this passage almost certainly derives from an older commentary on Brahmagupta rather than from Brahmagupta's verses directly.
  - **A. Weber (1863)**, *"Ueber die Metrik der Inder"*, *Indische Studien* Vol. 8 (pp. 426–457 on Piṅgala 8.20–35) — opened directly via Internet Archive. Edits and analyzes Piṅgala's *Chandaḥsūtra* with Halāyudha's commentary and the Ṛk/Yajur recensions (*adhvan*, *ekottarakramaśaḥ*, *pare pūrṇam*); mentions Pṛthūdaka on Chapters 12.10 and 12.17 via Colebrooke, without treating Chapter 20.
  - **J. Shah (2013)**, *"A History of Piṅgala's Combinatorics"*, *Gaṇita Bhāratī* 35 (44 pp., archived author PDF) — opened directly. Translates and compares combinatorial rules across Piṅgala, Bharata, Janāśraya, Virahāṅka, Mahāvīra, Jayadeva, Jayakīrti, Kedāra, and Hemacandra; explicitly omits Brahmagupta's Chapter 20 on p. 4 as *"too corrupted to make any sense out of it; even the commentator Pṛthudaka skips over it."*
  - **Classical Sanskrit primary sources opened during the blind restoration:** Piṅgala *Chandaḥsūtra* with Halāyudha's *Mṛtasañjīvanī* (1874 ed.), Kedāra Bhaṭṭa *Vṛttaratnākara* Ch. 6 with Sulhaṇa, Virahāṅka *Vṛttajātisamuccaya* Ch. 6 with *Ṭīkā* (Velankar), Jayadeva Ch. 8 with Harṣaṭa, Jayakīrti Ch. 8, Hemacandra Ch. 8 (all in Velankar's *Jayadāman*), Bhāskara II *Līlāvatī* vv. 112–116, Nārāyaṇa Paṇḍita *Gaṇitakaumudī* Ch. 13 (*Aṅkapāśa*), Bharata *Nāṭyaśāstra* Ch. 14–15, and *Agni Purāṇa* Ch. 334.
- **Not opened:**
  - **L. Alsdorf (1933)**, *"Die Pratyayas: Ein Beitrag zur indischen Mathematik"*, *Zeitschrift für Indologie und Iranistik* 9, pp. 97–157 (English trans. S. R. Sarma, *Indian Journal of History of Science* 26(1), 1991, pp. 17–61) — not opened (no open downloadable copy reached during this work; known only via citations in Montelle 2026 and Shah 2013).
  - **T. Kusuba (1993)**, *Combinatorics and Magic Squares in India: A Study of Nārāyaṇa Paṇḍita's Gaṇitakaumudī, Chapters 13–14*, Ph.D. thesis, Brown University — not opened (restricted to library/ProQuest holdings; we consulted Nārāyaṇa's Sanskrit Ch. 13 directly).

Because Alsdorf (1933/1991) and Kusuba (1993) were not opened and the forthcoming Adyar edition is not yet published, we make no claim that any interpretation below is "first" or unprecedented; we state only what our witnesses, calculations, and blind test directly show.

---

## 2. The Blind Test: What We Had, What We Did Not Have, and What Came Out

Because Montelle (2026) reports preliminary findings from the newly discovered Adyar commentaries, Chapter 20 offered an unusual opportunity to test our restoration workflow **blind**:

- **What we had:** photographs and transcriptions of three witnesses (Dvivedin's 1902 Benares print, single readings from the 1966 critical print, and the Devanāgarī manuscript dated 1497 CE), the classical Sanskrit prosody and arithmetic treatises listed above (Piṅgala, Kedāra, Virahāṅka, Jayadeva, Jayakīrti, Hemacandra, Bhāskara II, Nārāyaṇa, Bharata, *Agni Purāṇa*), our deterministic meter checker, and Python to run every candidate rule on small cases.
- **What we did not have:** Montelle (2026), the Adyar Malayalam manuscript, Pṛthūdakasvāmin's commentary, the anonymous commentary, or al-Bīrūnī's *India* Chapter XIII (not yet opened at the time of the blind run).
- **Checksum and freeze record:** The complete blind restoration (`RESTORED.md`, Gemini 4 Neon at extra high effort, audited independently against the page scans) and its executable test suite (`check.py`, verifying all 20 verses in meter and running every computable rule) were completed, hashed, and frozen in our local log at **05:08:36 UTC, 25 December 2026** before Montelle (2026) was opened:
  - `RESTORED.md`: SHA-256 `e38f3b2e926687d20d8a471ae47e76a716dbda55b4cafed6c4b7323c26d89888`
  - `check.py`: SHA-256 `9dfcad1140bfc2b443896d09f9b80566d105305f33d0fb1834810559c75ae792`

### What the Blind Test Does Not Show

- **Training data and publication dates:** Google DeepMind's Gemini 4 Neon model card ([deepmind.google/models/model-cards/gemini-4-neon](https://deepmind.google/models/model-cards/gemini-4-neon/), published 18 November 2026) documents a **March 2026** knowledge cut-off, while Montelle's ICM 2026 paper ([doi:10.1137/25M180634X](https://doi.org/10.1137/25M180634X)) was published online on **13 July 2026** (CrossRef) with no earlier arXiv or OpenAlex preprint found. Still, because the Adyar rediscovery occurred in 2024 and earlier conference talks or post-training data cannot be audited exhaustively, prior exposure cannot be ruled out completely. What independently speaks against memorization of Montelle (2026) is that our blind run read *sopa* where Montelle has *soma*, missed that `20.9` is *uddiṣṭa*, and had no hint of *akṣara-yantra* for `20.18`.
- **Al-Bīrūnī's *India* (English, 1888):** Already gives the 4-syllable foot and the 17 two-foot rows for 24-syllable *gāyatrī*. We opened it only after the test, but a model can know it from training; `91` and `165` are not in it.
- **Standard *gāyatrī*:** 24 syllables is the standard *gāyatrī* example, so `91` and `165` follow once the rules are read out of verses `20.4` and `20.5`. The evidence is reading those rules from the damaged witnesses, not the numbers alone.
- **Checksum and timestamp:** The SHA-256 hash shows that the files have not changed since they were recorded; the time (`05:08:36 UTC`) comes from our own local log, not an external timestamping authority.

### Summary of the Blind Comparison Against Montelle (2026)

Comparing the frozen blind restoration verse by verse against Montelle (2026, Table 1 on p. 615, translation of v. 1 on p. 615, and commentators' worked examples on pp. 615–619) yielded **16 same**, **3 partly** (`20.6`, `20.7`, `20.18`), and **1 missed** (`20.9`). Because many topics (*prastāra*, *saṃkhyā*, *naṣṭa*, *uddiṣṭa*, *meru*, *dhvaja*, *mandara*) are named in the Sanskrit text itself, matching those labels alone proves little. The real evidence lies in the specific rules, numbers, errors, and open questions:

1. **Where the blind test agreed on rule and numbers (`20.1`, `20.2a`, `20.4`, `20.5`):**
   - On `20.1` and `20.2a`, restoring the 1497 manuscript readings (`पादाश्चतुष्ककाः शेषयुक्तोऽन्त्यः` and `एकैकयुतविहीनावाद्यन्तौ`) recovered the exact 4-syllable minimum foot rule and the 2-foot sweep (`4, 20` down to `20, 4`, 17 rows).
   - On `20.4` (additive *saṃkhyā*, restoring `त्र्यूनोऽन्त्यो` and `ताश्चाधोऽधो व्येकाः` from the 1497 manuscript) and `20.5` (multiplicative *saṃkhyā*, restoring `रूपाद्युद्धृतघाते` from the 1497 manuscript and 1966), our frozen restoration and `check.py` independently chose the 24-syllable *gāyatrī* meter for 3 and 4 *pādas* and computed `91` (`p = 3`) and `165` (`p = 4`, explicitly writing out `9 × 10 × 11 / (1 × 2 × 3) = 165` under `20.5`)—matching the exact formulas and worked numbers that Montelle (2026, pp. 617–618) quotes from the two Adyar commentaries (`13+12+…+1 = 91`, `45+36+…+1 = 165`, `13×14/(1×2) = 91`, `9×10×11/(1×2×3) = 165`). Our frozen test list did not include the 2-*pāda* case `(24, 2)` (it tested `(11, 2)` → `4`), though the same restored rule (`A - 3` / $g/1$) evaluates directly to `17/1 = 17` at $N = 24, p = 2$.
   - All three witnesses (1497 MS, 1966, and the Adyar Malayalam MS) agree on preserving **20 verses** (restoring `20.14a`, which Dvivedin 1902 lost by splicing `20.14a`a onto `20.15`b), matching the colophon in `20.19(20)` ("20 *āryā* verses").
2. **Where the blind test failed or fell short (`20.9`, `20.7`, `20.6`, `20.18`, `20.1`):**
   - **Missed (`20.9`):** Lacking the word *uddiṣṭa*, we attached `20.9` to `20.8` (*naṣṭa*). Montelle's Table 1 shows `20.9` is *uddiṣṭa* (pairing with `20.7`, *prastāra* alternative, while `20.10` is *uddiṣṭa* alternative).
   - **Mis-grouped (`20.7`):** Although our verse entry for `20.7` described a middle-value/symmetric construction, the summary section of `RESTORED.md` erroneously grouped `20.7` under *naṣṭa* (`20.7–20.10a`) rather than *prastāra (alternative)*.
   - **Partial matches (`20.6`, `20.18`):** Table 1 classifies `20.6` as *prastāra*, whereas the 1497 manuscript clearly reads `अध्वा द्विगुणा व्येकाङ्गुलानि` (writing space = `2S - 1` finger-widths, matching `20.19`); and Table 1 reveals the title *akṣara-yantra* for `20.18(19)`, pointing beyond our provisional suffix-sum binomial table.
   - **Word-level divergences in `20.1`:** Montelle reads *soma* ("Soma meters"), "first and last *pādas*", and a descriptive first half, whereas re-examination of the 1497 manuscript folio 50r/50v confirms an unmistakable open-bowl `प` (*sopāḥ*, *sopeṣu*, *sopāt*) in all three verses (`20.1`, `20.3`, `20.10`) alongside `प्राग्वत्` ("as before"). Because *pa* and *ma* are easily confused in both Devanāgarī and Malayalam script, the commentaries' glosses on all three verses will settle the reading.
3. **Specific findings offered for comparison with the Adyar commentaries:**
   - **Proposed reversal of *naṣṭa* and *uddiṣṭa* in `20.13`–`20.14` (and possibly `20.8`, `20.10b`):** Whereas Janāśraya (c. 600 CE), Virahāṅka, Halāyudha, Kedāra, and Hemacandra uniformly define *naṣṭa* as index → meter and *uddiṣṭa* as meter → index, Brahmagupta's `20.13` (*naṣṭe*) multiplies from the last foot ($x \mapsto x K_i - (K_i - p_i)$, meter → index), and `20.14` (*uddiṣṭe*) divides repeatedly by the pattern-count (index → meter). Because *naṣṭe* (4 morae) and *uddiṣṭe* (6 morae) cannot be swapped without breaking the *āryā* meter (`32+27` and `28+27`), a copyist could not simply have exchanged the two words; if our reading of the rules is right, Brahmagupta himself used them this way round (*naṣṭe* = when the serial number is lost; *uddiṣṭe* = when the serial number is specified), unparalleled in any other surveyed Indian treatise. A post-test fresh-context red-team audit confirmed that `20.13`–`20.14` resist refutation, `20.10b` (`शेषाक्षराण्यन्ते`) favors the same reversed direction, `20.8` works mathematically in both directions, and `20.9` is genuinely open (not Piṅgala 8.24–25).
   - **Proposed rules for *dhvaja-yantra* (`20.16`) and *mandara-yantra* (`20.17`):** Montelle's Table 1 notes that the three *yantra* verses require further study. Our blind test proposes—and verifies against brute-force enumeration—that *dhvaja* (`20.16`, via 1902's `ऽनन्तराद्विरूपोऽधः`, "next entry to the right minus 1, placed below") tabulates the **first serial numbers** in the *prastāra* for each count of light syllables (e.g., `[1, 3, 7, 15, 30, 60, 120]` for $H = 16$), and *mandara* (`20.17`, subject to our metrical conjecture `संशुद्धैर्` and implicit pre-square steps) tabulates the complementary **last serial numbers** (`[121, 181, 211, 226, 234, 238, 240]`). The Adyar commentaries will decisively confirm or refute both proposals.

---

## 3. The Restored Chapter (`20.1`–`20.19`, Including `20.14a`)

Every proposed verse below scans cleanly as *āryā* (`30 + 27` morae, 0 faults, 0 licences). Status labels preserve the strict three-tier classification of our frozen blind restoration (**proved by calculation**, **probable**, **open**), with post-comparison notes added in brackets where Montelle (2026) adds new information. Where a rule generalizes or echoes Piṅgala's *Chandaḥsūtra*, Piṅgala is credited explicitly.

### Part I: Vedic Foot-Length Partitions (`20.1`–`20.10`)

- **`20.1` (`MS 1`) — `probable`** *(core 4-syllable rule confirmed by Montelle 2026; *sopa* vs. *soma*, *prāgvat*, and `20.1a` parsing await the Adyar commentaries)*
  > ऋग्वर्गः पर्यायः समूहयोगावयुक्षु युग्मेषु ।
  > सोपाः प्राग्वत् पादाश्चतुष्ककाः शेषयुक्तोऽन्त्यः ॥
  *For a verse, the varga, paryāya, samūha, and yoga classes belong to odd and even counts, and the sopa forms work as before. Make each foot 4 syllables long, and add the remainder to the last foot.*

- **`20.2` (`MS 2`) — `probable`** *(2-pāda rule `4, 20` → `20, 4` confirmed by Montelle 2026, p. 616; `20.2b` open)*
  > एकैकयुतविहीनावाद्यन्तौ तद्विपर्ययो यावत् ।
  > वर्गादिष्वसमयुजः क्रमोत्क्रमाद्वर्धयेत् पादान् ॥
  *Increase the first foot and decrease the last foot by 1 each time until they swap places. In the varga and the other classes, increase the odd and even feet in direct and reverse order.*

- **`20.3` (`MS 3`) — `open`** *(proposed edit `द्व्याद्याः` → `द्व्याद्यान्`; Table 1 confirms *prastāra*; exact *sopa* / *yavamadhya* rule open)*
  > एकैकेन द्व्याद्यान् सोपेष्वधिकेषु तत्प्रतिष्ठेषु ।
  > वर्गादिरभीष्टान्तः प्रस्तारो भवति यवमध्यः ॥
  *Increase the 2nd and onward feet by 1 each in the sopa forms and in larger meters founded on that Pratiṣṭhā base [v.l. entered therein]. The listing that begins with varga and ends with the desired meter is barley-bellied [v.l. arises from the barley-middle].*

- **`20.4` (`MS 4`) — `proved by calculation`** *(exact additive sums `91` and `165` confirmed by Montelle 2026, pp. 617–618)*
  > त्र्यूनोऽन्त्यो द्विपदाग्रं त्रिपदाद्यानामतः पृथक् संख्या ।
  > ताश्चाधोऽधो व्येकाः पृथगन्ताद्रूपमूर्ध्वयुतम् ॥
  *The last foot minus 3 is the total count for 2-footed meters. From this come the separate counts for 3-footed meters and upward: write those numbers one below another, each 1 less than the one above, and separately add upward from 1 at the bottom.*

- **`20.5` (`MS 5`) — `proved by calculation`** *(exact formulas `17/1 = 17`, `(13×14)/(1×2) = 91`, `(9×10×11)/(1×2×3) = 165` confirmed by Montelle 2026, p. 618)*
  > यावत्पादा व्येका गच्छाद्वर्णेष्वथैकवृद्धेषु ।
  > रूपाद्युद्धृतघाते वर्गाद्यानां परा संख्या ॥
  *Starting from the number of terms, take as many numbers increasing by 1 as the number of feet minus 1. Multiply them together and divide by the product of 1, 2, and so on up to the same count. That gives the final count for the varga and the other classes.*

- **`20.6` (`MS 6`) — `probable`** *(proposed edit `अर्धाद्द्विगुणा` → 1497 MS `अध्वा द्विगुणा`; Table 1 labels *prastāra*, while `20.6b` echoes the `2S - 1` writing-space formula of Piṅgala's Ṛk recension / Kedāra 6.9 and `20.19`)*
  > रूपाधिकपादार्धे विषमेषूर्ध्वः समेषु पादार्धे ।
  > अध्वा द्विगुणा व्येकाङ्गुलान्यधस्तस्य सर्वेषाम् ॥
  *When the number of feet is odd, the upper part stands at half of 1 more than the number of feet, and when even, at half the number of feet. Below it, for all of them, the writing space is twice the count less 1 digits.*

- **`20.7` (`MS 7`) — `open`** *(Table 1 clarifies `prastāra (alternative)`, correcting our blind summary grouping under *naṣṭa*)*
  > मध्यैस्तथार्धहीनैः क्रमपादैर्व्यस्ततुल्यपादाद्यैः ।
  > विषमेषु व्येकं मध्ये प्रोह्याद्यान्यतः कुर्यात् ॥
  *Work with the middle values, with those diminished by half, with the feet in direct order, and with those beginning with the equal feet in reverse order. When the count is odd, subtract the value minus 1 in the middle, and form the first ones from this.*

- **`20.8` (`MS 8`) — `probable`** *(Table 1 confirms *naṣṭa*; works mathematically in both directions on the `20.4` simplex table — classical downward subtraction verified in `check.py`, or reversed feet → number summing `a_1 - 3` counts minus surplus below; awaits commentaries)*
  > सैकक्रमतुल्याद्यैर्न्यासोऽभ्यधिको विशोधितश्चाधः ।
  > संख्यैक्यं तादृक् यादृक् प्रथमस्त्रिरहितो नष्टे ॥
  *Set down the layout starting with the entries equal to the direct order plus 1. Whenever the given number is larger, subtract each entry down the column. When finding what is lost, the combined count matches the first foot minus 3.*

- **`20.9` (`MS 9`) — `open`** *(missed in blind test; Table 1 identifies as *uddiṣṭa*, pairing with `20.7`)*
  > माध्यैः कृतैश्च दलितैः समसंख्यायां क्रमोत्क्रमात् क्षेप्यम् ।
  > विषमायां व्येकायां दलं क्रमादुत्क्रमात्सैकम् ॥
  *With the middle values formed and halved, when the count is even, add the half in direct order and in reverse order. When the count is odd, subtract 1, then add the half in direct order and the half plus 1 in reverse order.*

- **`20.10` (`MS 10`) — `open`** *(proposed edit `कल्प्योपचिते` → 1497 MS `कल्प्योपचितो`; Table 1 confirms `uddiṣṭa (alternative)`; `20.10b` verified as inverse of `20.8`, `20.10a` open)*
  > समसंख्यायां सोपात् क्रमोत्क्रमाभ्यां तथैव विषमायाम् ।
  > कल्प्योपचितो दृष्टे प्रथमः शेषाक्षराण्यन्ते ॥
  *When the count is even, proceed from the sopa in direct and reverse order, and likewise when it is odd. When [an entry] is given, the first [foot yields] the accumulated layout-count, and the remaining syllables go at the end.*

### Part II: Classical (*Laukika*) Heavy-and-Light Meter Combinatorics (`20.11`–`20.19`)

- **`20.11` (`MS 11`) — `probable`** *(Table 1 confirms *saṃkhyā*; builds on Piṅgala 5.2–5 and 8.28–31 for $K = 2^n$, $K^2 - K$, $K^4 - K^2$)*
  > समदलसमविषमाणां संख्या पादार्धसर्वकल्पवधः ।
  > स्वाद्यवधोऽन्यैः पादैः स्वपरस्य प्राग्वधः सैकैः ॥
  *The count of equal, half-equal, and uneven meters is the product of the patterns of a foot, of a half-verse, and of the whole verse. For different feet, multiply its own first count by the other feet; and for the class after it, take the product of the preceding counts with the count plus 1.*

- **`20.12` (`MS 12`) — `proved by calculation`** *(Table 1 confirms *prastāra*; base-$K$ generalization of Piṅgala 8.20–22)*
  > आद्यादनन्तरोऽधः कल्प्योऽन्यत् तुल्यमाद्यकल्पः प्राक् ।
  > न्यासो वर्गोऽन्योनः प्रस्तारोऽर्धसमविषमाणाम् ॥
  *Below the first [unexhausted] entry, place the next pattern; keep the rest the same, and place the first pattern before it. That layout, the square less the other [class], is the listing of half-equal and uneven meters.*

- **`20.13` (`MS 13`) — `probable`** *(proposed avagraha `नष्टेऽन्त्यात्`; Table 1 confirms *naṣṭa*; meter rules out a simple copyist swap with `उद्दिष्टे`, and `20.13a` Horner multiplication $x \mapsto x K_i - (K_i - p_i)$ runs meter → index; single vs. two-step equal-meter reduction in `20.13b` awaits commentaries)*
  > नष्टेऽन्त्यात् स्वाधस्थोनकल्पघातोऽर्धतुल्यविषमाणाम् ।
  > व्येकः पृथक् स्ववर्गोद्धृतः फलं तुल्यकल्पानाम् ॥
  *When finding what is lost for half-equal and uneven meters, start from the last foot, multiply by each foot's pattern-count, and subtract the patterns standing below it. For meters with equal pattern-counts, subtract 1, set it aside separately, and divide by its own count or its square to get the result.*

- **`20.14` (`MS 14`) — `proved by calculation`** *(Table 1 confirms *uddiṣṭa*; meter rules out a simple copyist swap with `नष्टे`, and repeated division runs index → meter; mixed-radix generalization of Piṅgala 8.24–25)*
  > उद्दिष्टे कल्पहृतेऽतीतैः प्रथमः फले सरूपेऽन्यः ।
  > असकृद्वर्गांशयुते सैके वार्धसमविषमाणाम् ॥
  *When a number is specified for half-equal and uneven meters, divide it by the pattern-count: the remainder gives the first foot, and the quotient plus 1 gives the next foot. Repeat this; or [for equal-length feet] first add the quotient by its own count or square, plus 1.*

- **`20.14a` (`MS 15`) — `probable`** *(missing as a separate verse in 1902, preserved in 1497 MS, 1966, and Adyar MS; Table 1 confirms *lagakriyā*; second half proved by calculation, first half probable)*
  > कल्पपृथग्गुरुलघुतुल्यवधैक्यं गुरुलघूनि यवमध्ये ।
  > दलसमविषमलघूनि स्वाद्यलघूनानि विषमेषु ॥
  *In a barley-bellied [unequal-footed] meter, the counts of heavy and light syllables are the sum of the products of the separate matching heavy and light pattern-counts. For half-equal and uneven meters, reduce the light-syllable counts in the odd places by their own preceding light-syllable counts.*

- **`20.15` (`MS 16`) — `proved by calculation`** *(Table 1 confirms `lagakriyā (alternative)`; first half restored from 1497 MS and 1966; *Meru* construction paired with Halāyudha on Piṅgala 8.34)*
  > द्व्याद्याः कोष्ठकवृद्ध्या लघुसंख्यैकादिभाजिताः प्राग्वत् ।
  > विषमेष्वाद्यलघूनो लघुभिर्मेरुः समादीनाम् ॥
  *Begin with 2 cells and add 1 cell per row. Find the light-syllable counts by dividing by 1, 2, and so on, just as before. Reduce them in the odd cells by the preceding light-syllable counts. That gives the Meru by light syllables for equal meters and the rest.*

- **`20.16` (`MS 17`) — `proved by calculation`** *(Table 1 names `dhvaja-yantra`, "require further study"; first-index table verified 100% by brute force via 1902's `ऽनन्तराद्विरूपोऽधः`)*
  > एकद्विकयोः परतो द्विसंगुणोऽनन्तराद्विरूपोऽधः ।
  > वर्गपराद्योनो दलसमविषमाणां ध्वजो लघुभिः ॥
  *After 1 and 2, double each entry onward; below each entry, place the next one to its right minus 1. Reduced after the square by the initial entries, that is the banner by light syllables for half-equal and uneven meters.*

- **`20.17` (`MS 18`) — `probable`** *(Table 1 names `mandara-yantra`, "require further study"; last-index mirror of *dhvaja*, relying on conjecture `संशुद्धैर्` and implicit pre-square steps)*
  > लघुसंख्यादौ परतो दलिताऽधोऽधश्च शुध्यति हृताद्यैः ।
  > द्विगुणान्तैः संशुद्धैर्वर्गपरैर्मन्दरो लघुभिः ॥
  *Set the light-syllable count at the beginning and halve it onward as far as it clears, subtracting the preceding divided entries down below. With the doubled last entries subtracted after the square, that is the Mandara by light syllables.*

- **`20.18` (`MS 19`) — `probable`** *(proposed edit `प्रस्तारादुक्तवद्` → MS/1966 `प्रस्ताराद्युक्तवद्`; Table 1 reveals title `akṣara-yantra`, "require further study")*
  > कृत्वाधोऽधः कल्प्यान्येकाद्येकोत्तरानधस्तेषाम् ।
  > स्वात्परतोऽन्यैक्यमधः प्रस्ताराद्युक्तवदिहाद्यैः ॥
  *Set the places one below another, and below them write the numbers from 1 upward with a common difference of 1. Below each entry, write the sum of the other entries after it. With the first entries here, prastāra and the rest work just as stated before.*

- **`20.19` (`MS 20`) — `proved by calculation`** *(proposed edit `षष्ट्येका ... स्यात्` → MS/1966 `षष्ट्यैका ... ध्वा`; Table 1 confirms *adhvan*, matching Piṅgala's Ṛk recension `ekone 'dhvā` and Kedāra 6.9)*
  > गुरुषष्ट्यैका विघटी द्विगुणा व्येकाङ्गुलानि संख्याध्वा ।
  > विंशतिरार्या विंशश्छन्दश्चित्युत्तरोऽध्यायः ॥
  *Sixty heavy syllables make 1 vighaṭī. The writing space is twice the count less 1 digits. This is the twentieth chapter, the Supplement on the Stack of Meters, in 20 āryā verses.*

---

Readers with access to the Adyar commentaries or other manuscripts of Chapter 20 are invited to check these readings, test the proposed rules for `20.13`–`20.14`, `20.16`, and `20.17` against Pṛthūdaka and the anonymous commentator, and submit corrections on GitHub.
