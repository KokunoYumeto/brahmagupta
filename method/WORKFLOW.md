# Reproducible Workflow for Restoring a Damaged Historical Text

**Core principle:** *A restoration is worth as much as the independent tests it passes.*

Large language models can read scans, transcribe script, compare variants, and translate—but they can also hallucinate familiar words, smooth away real corruptions, or echo what they expect to see. This workflow turns those weaknesses into measurable, checkable steps. Every transcription is blind, every manuscript reader is calibrated with secret traps, every textual edit is logged in a reversible table where the target text must occur **exactly once**, and every decision is filtered through hard, non-AI checks (meter, arithmetic, internal cross-checks, and full translation).

The companion programs in `tools/` (`check_metre.py`, `compare_witnesses.py`, `plant_traps.py`, `apply_edits.py`, and `test_tools.py`) run with Python's standard library alone, require no external packages, and contain no hard-coded paths.

---

## 1. Prerequisites

1. **Page images of at least two independent witnesses** (for example, an older public-domain printed edition and a second edition or a manuscript). A single witness cannot distinguish a printing mistake from an authorial quirk unless a hard internal test (like meter or arithmetic) flags it.
2. **Access to one or two capable multimodal/text models** (for reading scans, weighing variants, and translating in fresh, separate contexts). Using a second model family—or at minimum a fresh context window with no prior conversation history—for verification prevents shared blind spots.
3. **Python 3.10+** (standard library only for the core workflow scripts; Pillow or similar only if you crop high-resolution page strips).
4. **A domain-specific independent test** (see Section 7): a formal meter checker, a formula/table recomputation script, a citation matcher, or a strict structural invariant.

---

## 2. Step-by-Step Procedure

### Step 1: Prepare clean image strips and choose a base witness
- Pick the cleanest public-domain witness as **Witness A (base)**.
- Slice pages into readable strips (e.g., 10–15 lines per image) with visible page/folio numbers on a header bar. Avoid feeding whole dense double-column pages at low resolution; squinting invites silent guessing.
- Keep a small zooming utility ready so any reader can enlarge an unclear cluster by 2×–3× before guessing.

### Step 2: Blind transcription of two witnesses
- Assign each witness to independent readers who **never see the other witness's text**.
- Instruct readers strictly to transcribe what is printed—never to correct spelling, meter, numbers, or sandhi (see Template 1 in Section 3).
- Assemble each witness into a simple JSON list of verse/paragraph records:
  ```json
  [
    {"ch": "1", "no": "2", "page": "2", "lines": ["...", "..."]}
  ]
  ```

### Step 3: Programmatic comparison
- Run `tools/compare_witnesses.py` to strip routine orthographic variation (for Sanskrit: nasal spellings, consonant doubling after *r*, *b*/*v* swaps, word boundaries, punctuation) and emit a tab-separated file `differ.tsv` of genuine textual differences, plus missing/extra verses:
  ```bash
  python tools/compare_witnesses.py witness_a.json witness_b.json --out differ.tsv
  ```
- Also run your independent structural test (for Sanskrit *āryā* verse, `tools/check_metre.py`) on both witnesses:
  ```bash
  python tools/check_metre.py witness_a.json
  python tools/check_metre.py witness_b.json
  ```
- Prioritize verses that fail the structural test in Witness A but pass in Witness B, and verses where the witnesses disagree on numbers, technical terms, or grammatical endings.

### Step 4: Manuscript collation with planted calibration traps
When you have photographs of a manuscript (Witness C), **never trust uncalibrated visual reading**. A model looking at both a printed text and a tricky manuscript hand can unconsciously report the printed text when the handwriting is hard.

1. Use `tools/plant_traps.py plant` to generate reader input files in which a small number of plausible, meaningful words (e.g., 10 per reader, 40 total) are secretly swapped to a different valid word of the same domain (such as "multiplied" ↔ "divided", "Sun" ↔ "Moon", "five" ↔ "seven"):
   ```bash
   python tools/plant_traps.py plant working_text.json --count 40 --seed 2026 --out-copy reader_in.tsv --out-key planted_key.json
   ```
   You can supply a custom domain-specific TSV of swap pairs via `--rules swaps.tsv` (two columns: `word_a<TAB>word_b`).
2. Give each reader only their slice of `reader_in.tsv`, the manuscript images, and a paleographic guide to the script (Template 2 in Section 3). Tell them that **some unmarked words have been altered on purpose** so they know their accuracy is measured, without telling them which ones.
3. Keep `planted_key.json` completely separate from the readers. When their reports come back (`reader_out.tsv`), score them automatically:
   ```bash
   python tools/plant_traps.py score planted_key.json reader_out.tsv
   ```
4. **Interpretation:** If a reader misses more than a tiny fraction of findable traps (ignoring traps that fall on physically missing folios), do **not** trust that reader's unprompted agreements—tighten image resolution, split into smaller chunks, or re-run with a stronger model. In the Brahmagupta restoration, 39 of 39 findable traps were caught (the 40th lay in a verse missing from the manuscript).

### Step 5: Weigh *every* remaining unexamined reading systematically
Do not stop after fixing broken meter and targeted questions. Extract **every** manuscript reading that is neither already in your text nor flagged as a clear scribal slip into a flat checklist (`left.tsv`: verse, working words, manuscript words, meter check, agreement with Witness B, remark).

Have a fresh reader weigh every single row against the whole verse, grammar, meter, calculation, and commentary, outputting `readings.tsv` with five TAB columns:
```text
verse	our words	new words	action	reason
```
where `action` is `take` (adopt into text), `note` (keep current text, record meaningful variant in apparatus), or omit/keep silently for trivial variants.

**Decision rule:** Adopt a variant only where the base text breaks grammar, meter, calculation, or plain sense, or is a demonstrable misprint. Where two readings are both good language and good sense, keep the base reading and record the variant in a note.

### Step 6: Apply reversible, logged edits and re-verify
Record every accepted change in two plain TAB-separated files (no silent hand-editing of the output JSON!):

- **`edit.tsv` (6 columns, word/phrase changes):**
  `ch	no	old_words	new_words	whence	reason`
- **`recast.tsv` (5 columns, whole-verse replacements or insertions such as `14a` after `14`):**
  `ch	no	new_full_verse	whence	reason`

Allowed provenance tags in `whence` (adapt to your witnesses): `print` (scan-typing correction), `ms` (manuscript alone), `66` (second edition alone), `ms66` (manuscript and second edition together), `metre` (metrical correction), `editor` (editorial note), `conjecture` (unattested conjecture—use sparingly and mark plainly).

**Hard safety invariant:** `old_words` must occur **exact count = 1** in the target verse. If it matches 0 times (already changed or mistyped) or 2+ times (ambiguous target), the script refuses the edit. Run:
```bash
python tools/apply_edits.py witness_a.json edit.tsv --recast recast.tsv --out text.json
```
Because `text.json` is rebuilt deterministically from `witness_a.json + edit.tsv + recast.tsv`, every single decision can be audited, challenged, or reversed in one line.

### Step 7: Translate in two fresh passes as a final textual audit
Even after meter and arithmetic checks pass, translating every sentence into plain modern prose exposes remaining corruptions (a damaged grammatical ending, an impossible technical noun, a misprinted constant).
1. Build a **primary-language-only glossary** from older lexica, commentaries, and parallel passages in the author's own text—quoting verbatim with exact source citations, without importing biased colonial or outdated modern equivalents.
2. Run **Pass 1 (Translator)** on chunks of 25–40 verses using Template 3 (Section 3), recording structured notes (`term`, `math`, `doubt`, `slip`).
3. Run **Pass 2 (Independent Second Reader)** in a completely fresh context holding the translation word by word against the original text, logging every correction in a TSV.
4. Whenever translation exposes a broken word in the base text, check the witnesses and page images, log a new line in `edit.tsv`, rebuild `text.json`, and re-translate the affected verses.
5. Finally, have a human or an independent model check a random sample drawn by program across every chapter directly against the original text.

---

## 3. Portable Prompt Templates

### Template 1: Blind Transcription from Page Scans

```text
You are transcribing [WORK TITLE] from scans of [WITNESS NAME] into a reliable
machine-readable text. Another reader is transcribing a different witness
without seeing yours, and a program will compare both texts letter by letter
and check formal invariants. That only works if you type what is actually
printed and NEVER what you think it should be. A silent correction hides the
exact errors we need to find.

Input: page strip image [IMAGE_FILE]. Read left column top to bottom, then
right column. Ignore fragments of neighboring lines at the top/bottom crop
edges. Omit raised footnote numbers, but keep figures that stand inside a line.

Output: [OUTPUT_FILE], UTF-8, TAB-separated, 4 columns, no header:
1. page number from the strip header
2. kind: v (verse/body line), h (heading or colophon), x (stray commentary)
3. exact text as printed: preserve every diacritic, vowel sign, punctuation
   mark, number, archaic spelling, and lacuna (....). Do NOT correct meter,
   grammar, numbers, or spelling.
4. empty, or your doubt (which signs are unclear and what else they could be;
   use "print:" for a clearly printed oddity). Column 4 never alters column 3.

Pay special attention to visually confusable sign pairs in this script:
[LIST CONFUSABLE PAIRS, e.g., Devanāgarī ब/व, भ/म, घ/ध, प/ष/य, च/व, न/त].

Work one image at a time: transcribe it, then re-read your output line by line
against the image and fix misreadings before moving to the next image. If a
cluster is small or blurred, crop and enlarge it 2x–3x before writing.
```

### Template 2: Manuscript Collation with Planted Traps

```text
You are collating photographs of manuscript [MS_NAME] against our working
text (called A) for [WORK TITLE]. Your report decides doubtful readings, so it
must state what actually stands on the leaf—never what you expect to see.

Input:
- [INPUT_TSV]: working text A, one unit per line (id<TAB>text), with targeted
  questions Q1, Q2, ... underneath selected units.
- [IMAGE_DIR]: folio images in reading order. Enlarge unclear areas 2x before
  deciding.

Script notes for this hand:
[LIST PALEOGRAPHIC FEATURES: e.g., archaic vowel placement, ligatures, digit
shapes, routine spelling habits not to be reported as variants.]

Method:
1. First read the manuscript line by itself, letter by letter; ONLY THEN
   compare it with A. Reading A first causes you to see what you expect.
2. Notice: a small number of unmarked words in A have been altered on purpose
   so we can measure reading accuracy. Report every genuine difference you see.

Output: [OUTPUT_TSV], UTF-8, TAB-separated, 5 columns, no header:
1. Question ID (Qk.n) for targeted questions, or "-" for any other difference.
2. Unit ID (e.g. 2.43).
3. For questions: "A" (matches A), "B" (matches second quoted reading), or the
   exact manuscript text. For "-": "words_in_A > words_in_MS". Report missing
   or added lines (in full), reordered units, marginal corrections, and colophons.
4. "sure" or "unsure".
5. Remark (write "slip" for an obvious scribal blunder, or explain damage;
   never silently fix A or guess unreadable text—write "?" for illegible signs).

Do NOT report routine orthographic variation: [LIST IGNORED SPELLING HABITS].
At the end, re-inspect every "unsure" entry at 2x magnification.
```

### Template 3: Translation with Primary-Language Glossary and Fresh Second Reader

**Pass 1 (Translator):**
```text
Translate these passages of [WORK TITLE] ([DATE]) into plain modern English
prose. In every passage a specialist is speaking to readers who know the
subject. Say clearly what the author meant without adding anything or leaving
anything out, and without erasing the author's own metaphors and cultural world.

Primary-language glossary (verbatim quotations from the author's own work and
older native lexica/commentaries; no colonial or anachronistic glosses):
[INSERT VERIFIED PRIMARY-LANGUAGE QUOTES]

Aligned technical terms for the edition:
[INSERT GLOSSARY TABLE]

Rules:
- Translate the exact text provided below. Never silently substitute a
  reading from memory or from another edition.
- If a verse appears grammatically broken, mathematically contradictory, or
  untranslatable, translate what stands there literally and add a note of kind
  "slip" or "doubt" explaining the exact problem.
- Write structured notes in 5 TAB columns:
  unit_id<TAB>kind(term|math|doubt|slip)<TAB>source_phrase<TAB>english<TAB>note
```

**Pass 2 (Independent Second Reader — fresh context window):**
```text
Compare this English translation of [WORK TITLE] sentence by sentence against
the original text. Check five things:
1. Accuracy: Is anything omitted, added, inverted (e.g. dividend vs. divisor,
   numerator vs. denominator, sign error), or attributed to the wrong quantity?
2. Consistency: Do all technical terms match the edition's glossary?
3. Voice: Does it read like a clear practitioner explaining the rule aloud,
   rather than stiff academic jargon?
4. Unflagged textual corruption: Does any awkward sentence actually indicate a
   damaged word in the source text? If so, check the witness variants before
   guessing.
5. Output the corrected translation and a TAB log of every substantive change:
   unit_id<TAB>old_english<TAB>new_english<TAB>reason
```

---

## 4. What a Human Should Decide — and How It Was Done Here

In this Brahmagupta edition, we did **not** have a human Sanskritist perform every editorial check. Plainly:

- **Decided by the person who commissioned the edition:** the policy on cultural and religious vocabulary (rendering loaded terms such as *sura* and *asura* from primary Sanskrit sources rather than colonial or Christianized equivalents), the overall scope, and publication decisions.
- **Decided by the two AI models:** choosing the base witness and verse numbering, weighing manuscript variants, entering the small set of unattested conjectures (`whence = conjecture` or `metre`), translating, and checking samples were carried out by **Claude Opus 5.6** (at effort max and effort high) and **Gemini 4 Neon** (at extra high effort). Every conjecture is explicitly tagged in the reversible logs (`text/edit.tsv`, `text/recast.tsv`), and every unresolved place stays marked as `doubt`.
- **Open for human review:** readers who know Sanskrit, Indian astronomy, or Sanskrit prosody are explicitly invited to examine those marked conjectures, doubts, and readings and submit corrections.

When a specialist human editor applies this workflow to another text, five judgments are best kept under direct human sign-off:

- **Choosing the base witness and editorial policy** (diplomatic text vs. eclectic critical text; whether to preserve traditional verse numbering when inserting omitted verses like `14a`).
- **Approving unattested conjectures** (`whence = conjecture` or `metre`). Every conjecture should be inspected individually and kept to a minimum; where witnesses are corrupt and no independent test forces a unique fix, leave the verse marked `doubt` rather than inventing plausible text.
- **Resolving cultural and terminological choices** (how to render loaded religious, philosophical, or historical vocabulary without importing later or colonial frameworks).
- **Verifying rights and provenance** before publishing any derivative text, reading, or image.
- **Final spot-checks against primary sources** (reading page images directly for key disputes, sampling chapters against the original language, and reviewing the complete list of open doubts before release).

---

## 5. What May and May Not Be Published of Witnesses

Check the copyright and licensing status of every witness before putting files in a public repository:

- **Public-domain printed editions** (e.g., an edition whose editor died well over 70–100 years ago, such as Dvivedin 1902, d. 1910): the plain text and your own transcription may be published freely, though be cautious about re-hosting third-party library scan images if the library asserts contractual restrictions.
- **Modern critical editions still under copyright or uncertain rights** (e.g., a 1966 printed critical edition): **never** publish the full transcription, apparatus, or page images. Consult it strictly as a control witness and cite only individual factual readings (single variant words or short phrases) with clear provenance in your apparatus (`whence = 66` or `ms66`), just as traditional critical editions cite readings from prior editions.
- **Manuscript photographs without an explicit open license:** **never** redistribute the photographs or cropped detail images of the manuscript leaves. Publish only your transcribed readings, folio/line citations, and paleographic descriptions.
- **Private workspace artifacts:** Keep local file paths, session identifiers, internal scratch files, and raw working notes completely out of the published repository.

---

## 6. Standalone Tools (`tools/`)

All scripts live in `tools/`, use only the Python 3 standard library, and pass their self-test suite (`python tools/test_tools.py`):

| Script | Purpose | Command |
|---|---|---|
| `check_metre.py` | Devanāgarī → IAST converter and deterministic *āryā*-family / syllabic meter checker (with optional classical-licence fallback). | `python tools/check_metre.py text.json` (or `--verse "…"`) |
| `compare_witnesses.py` | Normalizes routine Sanskrit orthographic variation and aligns two witness JSONs into a TSV of genuine differences and missing/extra verses. | `python tools/compare_witnesses.py witness_a.json witness_b.json --out differ.tsv` |
| `plant_traps.py` | Plants secret, plausible altered words into reader comparison copies (`plant`) and scores reader reports against the hidden key (`score`). | `python tools/plant_traps.py plant text.json --count 40 --seed 42 --out-copy in.tsv --out-key key.json` |
| `apply_edits.py` | Rebuilds a restored JSON deterministically from a base witness + `edit.tsv` + optional `recast.tsv`, enforcing exact `count == 1` target matches and checking meter. | `python tools/apply_edits.py base.json edit.tsv --recast recast.tsv --out text.json` |
| `test_tools.py` | End-to-end automated self-test covering all four tools, including rejection of ambiguous or missing edit targets. | `python tools/test_tools.py` |

---

## 7. Independent Tests for Other Genres of Texts

In Brahmagupta, **Sanskrit meter** and **mathematical/astronomical calculation** acted as rigid external referees that could veto a plausible-looking reading without relying on any model's intuition. Other historical genres have their own independent tests that can play the exact same role:

- **Verse in other traditions (Greek, Latin, Arabic, Persian, Classical Chinese, European medieval verse):** quantitative scansion (hexameter, elegiacs, *ʿarūḍ* meters), tonal parallelism and rhyme-table checks (*pingshui* / *Qieyun* rhyme classes in Chinese regulated verse), syllable counts, and strict stanzaic/acrostic patterns.
- **Historical chronicles, astronomical diaries, and legal/charter corpora:** calendar and weekday cross-checks (computing Julian/Gregorian, Hijri, *saṃvat*, or sexagenary *ganzhi* cycle consistency—for instance, verifying whether a colophon's lunar date truly fell on a Sunday), eclipse retro-calculation, regnal-year arithmetic, and prosopographical cross-checks across independent archives.
- **Accounting ledgers, census rolls, star catalogs, and mathematical or trigonometrical tables:** row and column sums, finite-difference smoothness checks (first and second differences immediately expose single-digit copying errors in Sine, chord, planetary, or tax tables), and unit-conversion identities.
- **Texts with rich indirect transmission (commentaries, anthologies, philosophical or medical treatises):** verbatim quotations (*testimonia*) embedded in later commentaries, lexica, or polemical works, where a commentator's word-by-word paraphrase often proves which grammatical ending stood in the archetype even when surviving prints are garbled.
- **Parallel translations into another language:** medieval Arabic, Tibetan, Syriac, Latin, or Chinese translations made from a lost older branch of the source language. Comparing a damaged passage against an independent translation often pins down exact technical vocabulary, missing clauses, or reversed signs.

Whatever the genre, design your pipeline around the hardest non-AI tests the subject offers. Let models handle the labor of reading, aligning, drafting, and proposing; let deterministic checks, trap calibration, and transparent reversible logs decide what survives into the final text.
