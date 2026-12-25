#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""compare_witnesses.py: Compare two transcribed witnesses verse by verse, ignoring
routine orthographic variation, and emit a TSV of genuine textual differences.

Zero external dependencies, no hard-coded paths.

Usage:
    python compare_witnesses.py witness_a.json witness_b.json --out differ.tsv
"""
import argparse
import difflib
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from check_metre import check_licence, check_verse, devanagari_to_iast


def normalize_iast(text: str) -> str:
    """Strip spaces, punctuation, figures, and routine Sanskrit spelling variation
    (nasals before stops, consonant doubling after r, b/v interchange, final m)."""
    s = re.sub(r"[०-९0-9।॥|*†‡\[\]()'\"\-\s.,;:]", "", text)
    s = devanagari_to_iast(s)
    s = re.sub(r"[ṅñṇnm](?=[kgcjṭḍtdpb])", "ṃ", s)
    s = re.sub(r"m(?=[yrlvśṣsh])", "ṃ", s)
    s = re.sub(r"r([kgcjṭḍtdpbmyvlnṇ])\1", r"r\1", s)
    s = re.sub(r"r(k|g|c|j|ṭ|ḍ|t|d|p|b)(\1h)", r"r\2", s)
    s = s.replace("b", "v").replace("ḷ", "l")
    s = re.sub(r"m$", "ṃ", s)
    return s


def verse_text(v: dict) -> str:
    return v["text"] if "text" in v else " ".join(v.get("lines", []))


def diff_spans(a: str, b: str, context: int = 8) -> list[tuple[str, str]]:
    """Return bracketed difference snippets between two normalized strings."""
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    spans = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        left_a = a[max(0, i1 - context):i1]
        right_a = a[i2:i2 + context]
        left_b = b[max(0, j1 - context):j1]
        right_b = b[j2:j2 + context]
        spans.append((f"{left_a}[{a[i1:i2]}]{right_a}", f"{left_b}[{b[j1:j2]}]{right_b}"))
    return spans


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare two witness JSON files verse by verse.")
    parser.add_argument("witness_a", help="Base witness JSON ([{ch, no, text|lines}, ...])")
    parser.add_argument("witness_b", help="Second witness JSON")
    parser.add_argument("--out", default="differ.tsv", help="Output TSV file path")
    args = parser.parse_args()

    wa = [v for v in json.loads(open(args.witness_a, encoding="utf-8").read()) if v.get("kind", "v") == "v"]
    wb = [v for v in json.loads(open(args.witness_b, encoding="utf-8").read()) if v.get("kind", "v") == "v"]

    map_a = {(str(v["ch"]), str(v["no"])): v for v in wa}
    map_b = {(str(v["ch"]), str(v["no"])): v for v in wb}

    rows = ["ch\tno\tstatus\tmetre_a\tmetre_b\tsnippet_a\tsnippet_b"]
    n_diff_verses, n_missing_b, n_missing_a, n_spans = 0, 0, 0, 0

    all_keys = list(map_a.keys()) + [k for k in map_b.keys() if k not in map_a]
    for ch, no in all_keys:
        va = map_a.get((ch, no))
        vb = map_b.get((ch, no))
        if va is None:
            n_missing_a += 1
            mb = check_verse([verse_text(vb)])
            rows.append(f"{ch}\t{no}\tonly_in_b\t-\t{mb[0] or 'bad'}\t\t{verse_text(vb)}")
            continue
        if vb is None:
            n_missing_b += 1
            ma = check_verse([verse_text(va)])
            rows.append(f"{ch}\t{no}\tonly_in_a\t{ma[0] or 'bad'}\t-\t{verse_text(va)}\t")
            continue

        ta, tb = verse_text(va), verse_text(vb)
        na, nb = normalize_iast(ta), normalize_iast(tb)
        if na == nb:
            continue
        n_diff_verses += 1
        ma = check_verse([ta])
        mb = check_verse([tb])
        ma_s = ma[0] if (ma[0] and not ma[2]) else ("lic" if check_licence([ta]) else "bad")
        mb_s = mb[0] if (mb[0] and not mb[2]) else ("lic" if check_licence([tb]) else "bad")
        for sa, sb in diff_spans(na, nb):
            n_spans += 1
            rows.append(f"{ch}\t{no}\tdiff\t{ma_s}\t{mb_s}\t{sa}\t{sb}")

    with open(args.out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(rows) + "\n")

    print(
        f"witness_a={len(wa)} witness_b={len(wb)} diff_verses={n_diff_verses} "
        f"diff_spans={n_spans} only_in_a={n_missing_b} only_in_b={n_missing_a} -> {args.out}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
