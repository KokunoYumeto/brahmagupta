#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_metre.py: Standalone Devanagari-to-IAST and Sanskrit arya-family metre checker.

Checks every verse in a JSON file ([{ch, no, text|lines}, ...]) or a single verse
passed on the command line. Zero external dependencies, no hard-coded paths.

Usage:
    python check_metre.py verses.json
    python check_metre.py --verse "जयति प्रणतसुरासुरमौलिगरत्नप्रभाछुरितपादः । कर्त्ता जगदुत्पत्तिस्थितिविलयानां महादेवः ॥"
"""
import argparse
import json
import re
import sys

CONSONANTS = dict(
    zip(
        "कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहळ",
        "k kh g gh ṅ c ch j jh ñ ṭ ṭh ḍ ḍh ṇ t th d dh n p ph b bh m y r l v ś ṣ s h ḷ".split(),
    )
)
VOWELS = dict(zip("अआइईउऊऋॠऌएऐओऔ", "a ā i ī u ū ṛ ṝ ḷ e ai o au".split()))
MATRAS = dict(zip("ािीुूृॄॢेैोौ", "ā i ī u ū ṛ ṝ ḷ e ai o au".split()))

VOW_RE = r"(?:ai|au|[aāiīuūṛṝḷeo])"
LONG_VOWELS = {"ā", "ī", "ū", "ṝ", "e", "ai", "o", "au"}
CONS_RE = r"(?:kh|gh|ch|jh|ṭh|ḍh|th|dh|ph|bh|[kgṅcjñṭḍṇtdnpbmyrlvśṣsh])"

MORA_NAMES = {
    (30, 27): "arya",
    (30, 30): "giti",
    (27, 27): "upagiti",
    (27, 30): "udgiti",
    (32, 32): "aryagiti",
}


def devanagari_to_iast(text: str) -> str:
    """Convert Devanagari Unicode string to IAST."""
    out = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch in CONSONANTS:
            nxt = text[i + 1] if i + 1 < n else ""
            if nxt == "्":
                out.append(CONSONANTS[ch])
                i += 2
                continue
            if nxt in MATRAS:
                out.append(CONSONANTS[ch] + MATRAS[nxt])
                i += 2
                continue
            out.append(CONSONANTS[ch] + "a")
        elif ch in VOWELS:
            out.append(VOWELS[ch])
        elif ch == "ं":
            out.append("ṃ")
        elif ch == "ँ":
            out.append("m̐")
        elif ch == "ः":
            out.append("ḥ")
        elif ch == "ऽ":
            out.append("'")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def syllable_weights(half_iast: str) -> list[int]:
    """Return syllable weights (1=light, 2=heavy) for one half-verse in IAST."""
    h = re.sub(r"a\s+(?=[iu])", "a·", half_iast.replace("'", ""))
    t = re.sub(r"[^a-zāīūṛṝḷṅñṭḍṇśṣṃḥ̐·]", "", h)
    t = re.sub(r"(?<=[aiuṛ])ch", "cch", t).replace("ccch", "cch")
    matches = [(m.start(), m.end(), m[0]) for m in re.finditer(VOW_RE, t)]
    weights = []
    for k, (_, end, vow) in enumerate(matches):
        gap = (t[end:matches[k + 1][0]] if k + 1 < len(matches) else t[end:]).replace("·", "")
        n_cons = len(re.findall(CONS_RE, gap))
        heavy = vow in LONG_VOWELS or "ṃ" in gap or "ḥ" in gap or n_cons >= 2 or k == len(matches) - 1
        weights.append(2 if heavy else 1)
    return weights


def check_feet(weights: list[int], total: int) -> list[str]:
    """Validate 4-mora gaṇa divisions for an arya-family half-verse."""
    feet, cur = [], []
    acc, foot_no = 0, 1
    faults = []

    def foot_size(idx: int) -> int:
        if total == 27 and idx == 6:
            return 1
        if idx == 8 and total in (27, 30):
            return 2
        return 4

    for w in weights:
        cur.append(w)
        acc += w
        target = foot_size(foot_no)
        if acc == target:
            feet.append(cur)
            cur, acc = [], 0
            foot_no += 1
        elif acc > target:
            faults.append(f"foot {foot_no} cut by a heavy syllable")
            feet.append(cur)
            acc -= target
            cur = [0]
            foot_no += 1
    if cur:
        feet.append(cur)

    for idx, f in enumerate(feet, 1):
        if f == [1, 2, 1] and idx % 2 == 1 and idx < 8:
            faults.append(f"foot {idx} is light-heavy-light (jagaṇa)")
    if total == 30 and len(feet) > 5 and feet[5] not in ([1, 2, 1], [1, 1, 1, 1]):
        faults.append(f"foot 6 is {feet[5]} (must be jagaṇa or four lights)")
    return faults


def judge_halves(h1: str, h2: str) -> tuple[str | None, tuple[int, int], list[str]]:
    """Judge a pair of IAST half-verses."""
    w1, w2 = syllable_weights(h1), syllable_weights(h2)
    sums = (sum(w1), sum(w2))
    name = MORA_NAMES.get(sums)
    if name:
        faults = [f"1st half: {x}" for x in check_feet(w1, sums[0])] + [
            f"2nd half: {x}" for x in check_feet(w2, sums[1])
        ]
        return name, sums, faults
    if len(w1) == len(w2) and len(w1) % 2 == 0 and (len(w1) // 2) in (8, 11, 12, 14, 15, 17, 19, 21):
        return f"syllabic {len(w1) // 2}", sums, []
    return None, sums, [f"morae {sums[0]} + {sums[1]}"]


def extract_pieces(lines: list[str]) -> list[str]:
    """Strip verse numbers/markers and split a Devanagari verse into IAST half-verses."""
    buf = ""
    for line in lines:
        line = re.sub(r"॥.*", "॥", line)
        buf += line[:-1] if line.endswith("-") else line + " "
    buf = re.sub(r"[*†‡\[\]()]", "", buf)
    buf = re.sub(r"(?<=[०-९0-9])\s*[।|]\s*(?=[०-९0-9])", " ", buf)
    buf = re.sub(r"\s*[०-९0-9]+\s*", "\u00a7", buf)
    buf = re.sub(r"\u00a7(?=[िीुूृेैोौंः])", "", buf).replace("\u00a7", " ")
    return [devanagari_to_iast(p.strip()) for p in re.split(r"[।|॥]", buf) if re.search("[क-हअ-औ]", p)]


def check_verse(lines: list[str]) -> tuple[str | None, tuple[int, ...], list[str]]:
    """Check metre of a Devanagari verse passed as a list of lines."""
    pieces = extract_pieces(lines)
    best = None
    if len(pieces) == 2:
        res = judge_halves(pieces[0], pieces[1])
        if res[0] and not res[2]:
            return res
        best = res
    totals = tuple(sum(syllable_weights(p)) for p in pieces)
    if len(pieces) >= 3 and all(x in (27, 30) for x in totals):
        faults = [f for p, t in zip(pieces, totals) for f in check_feet(syllable_weights(p), t)]
        return f"{len(pieces)} half verses", totals, faults
    words = " ".join(pieces).split()
    for cut in range(3, len(words) - 2):
        res = judge_halves(" ".join(words[:cut]), " ".join(words[cut:]))
        if res[0] in ("arya", "giti", "upagiti", "udgiti") and not res[2]:
            return res[0] + ", cut found", res[1], []
        if res[0] and best is None:
            best = res
    return best or (None, totals, [f"{len(pieces)} pieces, {'+'.join(map(str, totals))} morae"])


def _half_licence(half_iast: str, target: int) -> str | None:
    """Test two classical Sanskrit prosodic licences on one half-verse:
    (1) short vowel before pr/br/tr/dr/gr/kr/hr/dv/sv/śr stays light;
    (2) light syllable at the pause after foot 3 (mora 11) counts as heavy.
    """
    w = syllable_weights(half_iast)
    if sum(w) == target and not check_feet(w, target):
        return ""
    clusters = [None] + [
        m.start()
        for m in re.finditer(r"(?<=[aiuṛ])\s*(?=(?:pr|br|tr|dr|gr|kr|hr|dv|sv|śr)[aāiīuūeoṛ])", half_iast)
    ]
    for pos in clusters:
        g = half_iast if pos is None else half_iast[:pos] + "\u00a4" + re.sub(r"^\s*[a-z]", "", half_iast[pos:])
        pauses = [None] + [m.start() for m in re.finditer(r"\s|(?<=[aiuṛ])m(?=[aāiīuūeoṛ])", g)]
        for q in pauses:
            w = syllable_weights(g.replace("\u00a4", ""))
            if q is not None:
                prefix = re.sub(r"[^a-zāīūṛṝḷṅñṭḍṇśṣṃḥ]", "", g[:q].replace("\u00a4", ""))
                n = len(re.findall(VOW_RE, prefix))
                if not n or n > len(w) or w[n - 1] == 2 or sum(w[:n]) != 11:
                    continue
                w = w[:]
                w[n - 1] = 2
            if sum(w) == target and not check_feet(w, target):
                tags = []
                if pos is not None:
                    tags.append("light before a cluster")
                if q is not None:
                    tags.append("heavy at the pause")
                return " ".join(tags)
    return None


def check_licence(lines: list[str]) -> str | None:
    """Return licence description if classical licences restore arya (30, 27), else None."""
    pieces = extract_pieces(lines)
    if len(pieces) != 2:
        return None
    a = _half_licence(pieces[0], 30)
    b = _half_licence(pieces[1], 27)
    if a is None or b is None:
        return None
    return f"{a} / {b}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Check Sanskrit arya-family metre of Devanagari verses.")
    parser.add_argument("input_json", nargs="?", help="JSON list of verses ({ch, no, text|lines})")
    parser.add_argument("--verse", help="Single Devanagari verse to check")
    args = parser.parse_args()

    if args.verse:
        res = check_verse([args.verse])
        lic = check_licence([args.verse])
        print(f"metre={res[0]} morae={res[1]} faults={res[2]} licence={lic!r}")
        return 0 if (res[0] and not res[2]) or lic else 1

    if not args.input_json:
        parser.print_help()
        return 2

    verses = json.loads(open(args.input_json, encoding="utf-8").read())
    clean, lic_cnt, bad = 0, 0, []
    for v in verses:
        if v.get("kind", "v") != "v":
            continue
        lines = v["lines"] if "lines" in v else [v["text"]]
        res = check_verse(lines)
        if res[0] and not res[2]:
            clean += 1
        else:
            lic = check_licence(lines)
            if lic is not None:
                lic_cnt += 1
            else:
                bad.append(f"{v.get('ch')}.{v.get('no')}: {res}")
    print(f"checked={clean + lic_cnt + len(bad)} clean={clean} licence={lic_cnt} out_of_metre={len(bad)}")
    for item in bad:
        print("  OUT:", item)
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
