# Brahmagupta, *Brāhmasphuṭasiddhānta* (628 CE): Restored Sanskrit Text, English Translation, Chapter 20 Blind Test, and Restoration Workflow

This repository contains the restored Sanskrit text, full working English translation with structured notes, primary-Sanskrit glossary, Chapter 20 blind restoration and comparison, and reproducible restoration workflow and Python tools for all 25 chapters of Brahmagupta's *Brāhmasphuṭasiddhānta* (Chapters 1–24 and the appended *Dhyānagrahopadeśādhyāya*, Chapter D).

1. **Restored Sanskrit text (`text/`):** **1,099 verses** (**1,090** in clean Sanskrit meter, **5** by classical prosodic licence, **4** out of meter where no better reading is attested), together with the complete reversible decision logs (`text/edit.tsv`, `text/recast.tsv`) and **6** pending Chapter 20 reading proposals (`text/ch20_proposals.tsv`).
2. **Complete English translation and glossaries (`translation/`):** All **1,099 verses** in 39 parts (`translation/parts/`), produced in two independent passes (translator + fresh second reader, Gemini 4 Neon at extra high effort) with **1,327** structured notes (**763** term, **517** math, **33** open doubts, **14** slips), a primary-Sanskrit glossary (`old_readers.tsv`, 73 verbatim quotations from classical Sanskrit sources), aligned terminology (`glossary.txt`, `words.tsv`), and 8 verbatim excerpts from H. T. Colebrooke's 1817 translation (`older_english.tsv`). Note: the final typeset reader PDFs (LaTeX book build) are not yet published here.
3. **Chapter 20 blind restoration and comparison (`ch20/`):** A blind restoration of Chapter 20 (*Chandaścityuttarādhyāya*) cryptographically frozen (`SHA-256 e38f3b2e926687d20d8a471ae47e76a716dbda55b4cafed6c4b7323c26d89888`, 25 December 2026, 05:08:36 UTC) prior to opening Clemency Montelle's ICM 2026 paper ("Counting on the Past: The Birth of Combinatorics in Classical India", *Proc. ICM 2026*, Vol. 7, pp. 609–625, doi:10.1137/25M180634X) on the 2024 rediscovery of the Adyar Library Malayalam manuscript with two medieval commentaries (by Aditya Kolachana, Clemency Montelle, Kim Plofker, and K. Ramasubramanian, with B. Balaji and Abhijith Sreekumar), followed by a verse-by-verse comparison (`ch20/COMPARISON.md`) and appendix (`ch20/APPENDIX.md`).
4. **Reproducible restoration workflow and standalone Python tools (`method/`, `tools/`):** Python 3 standard-library-only tools (zero external dependencies, zero hard-coded paths) for multi-witness alignment, deterministic Sanskrit meter checking, trap-calibrated manuscript reading, and single-occurrence reversible edit application.

---

## Repository Contents

```text
text/
  text.json           Restored Sanskrit text (1,099 verses, with embedded provenance)
  edit.tsv            393 reversible word/phrase decisions (ch, no, old, new, whence, note)
  recast.tsv          30 whole-verse replacements and insertions
  chapters.tsv        25-chapter index (number, Sanskrit name, English name, contents)
  ch20_proposals.tsv  6 further Chapter 20 improvements proposed from the blind study

translation/
  parts/              39 translated parts (bg_01_ch1p1.txt .. bg_39_chDp2.txt, 1,099 verses + 1,327 notes)
  glossary.txt        Aligned Sanskrit-to-English technical vocabulary
  old_readers.tsv     73 verbatim primary-Sanskrit quotations from classical treatises and lexica
  older_english.tsv   8 verbatim comparison excerpts from H. T. Colebrooke (1817)
  words.tsv           74 harmonized technical-term groups across all 39 parts

ch20/
  RESTORED.md         Frozen blind restoration of Chapter 20 (unchanged since 05:08:36 UTC)
  FROZEN.txt          SHA-256 cryptographic freeze record
  COMPARISON.md       Verse-by-verse comparison of the blind restoration vs. Montelle (2026)
  APPENDIX.md         Chapter 20 appendix: restored text, blind test, and prior scholarship
  check.py            Standalone executable check of all 20 verses (meter + combinatorics)

method/
  APPENDIX.md         "How the Text Was Restored" (for general readers)
  WORKFLOW.md         Step-by-step manual & prompt templates for restoring another text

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
#    (expects 1,090 clean, 5 classical licence, 4 out of metre: 8.4, D.31, D.60a, D.71;
#     exits with status code 1 because those 4 known verses remain out of metre)
python tools/check_metre.py text/text.json

# 3. Verify all 20 Chapter 20 verses (meter + combinatorial calculations)
python ch20/check.py

# 4. Verify the frozen SHA-256 fingerprint of ch20/RESTORED.md
sha256sum ch20/RESTORED.md
# Expected: e38f3b2e926687d20d8a471ae47e76a716dbda55b4cafed6c4b7323c26d89888
```

---

## Witnesses, Rights, and Provenance

- **Base text:** Sudhākara Dvivedin's Benares edition (*The Pandit*, 1901–1902; public domain, editor died 1910).
- **Control witnesses (readings only):**
  - The 1966 critical edition (New Delhi): consulted only for individual control readings (`whence = 66` or `ms66`); neither its full text nor its page images are included.
  - A Devanāgarī manuscript dated *saṃvat* 1554 (1497 CE, Bhṛgupura on the Revā; Bhau Daji Memorial, Mumbai): consulted only for textual readings (`whence = ms` or `ms66`); no photographs or crops of the manuscript are included.
- **Texts typed by others:** Takao Hayashi typed chapters 12, 18, 19, 20 and part of 21 (1993, revised 2002; CC BY-NC-SA). We compared our text with his, and some notes in `text/edit.tsv` say "so Hayashi". His text is not reproduced here. Mantha Srinivasu published chapters 12 and 18 in 2026; those files are restricted, and we have not seen them.
- **Who did what:** This is AI work. Claude Opus 5.6 typed the two prints from the scans (effort high), read the manuscript of 1497, and decided on the text and checked samples of the translation (effort max). Gemini 4 Neon (extra high effort) weighed the remaining readings of the manuscript, translated, restored chapter 20, and wrote the comparison, the workflow and the tools.
- **Comparison excerpts:** H. T. Colebrooke, *Algebra, with Arithmetic and Mensuration* (London, 1817; public domain).
- **License:** Our original work in this repository (code, notes, translation, appendices, workflow) is dedicated to the public domain under CC0 1.0 Universal (see `LICENSE`).
- **Note on frozen `ch20/RESTORED.md`:** `ch20/RESTORED.md` is kept byte-for-byte identical to the pre-paper freeze (`SHA-256 e38f3b2e926687d20d8a471ae47e76a716dbda55b4cafed6c4b7323c26d89888`) so anyone can verify its cryptographic hash. It therefore retains original working-folder relative filenames (`scan1902/`, `strips66/`, `ms1497/`, `scratch/ms_crops/`) referring to non-redistributed scans and detail crops; no scan images or host paths are included in this repository.

---

## What the Blind Test Does Not Show

- The paper came out in 2026. The model that restored chapter 20 had not opened it, but we cannot rule out that it was in the model's training data. Two things speak against that: the model missed the subject of verse 9, and it read *sopa* where the paper has *soma*.
- al-Bīrūnī's *India*, in English since 1888, already has the foot of four syllables and the 17 rows for a meter of 24 syllables. The model opened it only after the test, but it may know it from its training.
- The checksum shows that `ch20/RESTORED.md` has not changed since it was noted. The time comes from our own log.
- In 16 of the 20 verses the subject is the one in the paper, but the Sanskrit often names the subject itself. What counts is the rules read out of verses 4 and 5.
- That Brahmagupta uses *naṣṭa* and *uddiṣṭa* the other way round is a hypothesis. The meter shows only that a copyist did not simply exchange the two words.

---

## Corrections Welcome

Readers who know Sanskrit, Indian astronomy, or Sanskrit prosody—and especially anyone working with further manuscripts or medieval commentaries—are invited to open an issue or pull request with corrections, alternative readings, or pointers to other damaged texts worth restoring with these tools.
