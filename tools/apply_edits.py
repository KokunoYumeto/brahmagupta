#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply_edits.py: Apply reversible, logged textual decisions (edit.tsv and recast.tsv)
to a base witness JSON, require every target string to match exactly once, check metre,
and write the restored JSON with full provenance.

Zero external dependencies, no hard-coded paths.

Format of edit.tsv (6 TAB columns, no header):
    ch  no  old_words  new_words  whence  reason

Format of recast.tsv (5 TAB columns, no header; replaces a whole verse or inserts a
missing verse such as '14a' immediately after '14'):
    ch  no  new_full_verse  whence  reason

Usage:
    python apply_edits.py base.json edit.tsv --recast recast.tsv --out text.json
"""
import argparse
import collections
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from check_metre import check_licence, check_verse


def load_edits(path: str) -> tuple[dict, int]:
    edits = collections.defaultdict(list)
    bad = 0
    for lineno, raw in enumerate(open(path, encoding="utf-8"), 1):
        line = raw.rstrip("\r\n")
        if not line or line.startswith("#"):
            continue
        cols = line.split("\t")
        if len(cols) < 6:
            print(f"ERROR edit.tsv:{lineno}: expected 6 TAB columns, got {len(cols)}")
            bad += 1
            continue
        edits[(cols[0], cols[1])].append(cols[2:6])
    return edits, bad


def load_recasts(path: str | None) -> tuple[dict, int]:
    recasts = {}
    bad = 0
    if not path:
        return recasts, bad
    for lineno, raw in enumerate(open(path, encoding="utf-8"), 1):
        line = raw.rstrip("\r\n")
        if not line or line.startswith("#"):
            continue
        cols = line.split("\t")
        if len(cols) != 5:
            print(f"ERROR recast.tsv:{lineno}: expected 5 TAB columns, got {len(cols)}")
            bad += 1
            continue
        recasts[(cols[0], cols[1])] = cols[2:5]
    return recasts, bad


def main() -> int:
    parser = argparse.ArgumentParser(description="Apply reversible edit.tsv/recast.tsv decisions and verify metre.")
    parser.add_argument("base_json", help="Base witness JSON")
    parser.add_argument("edit_tsv", help="Word-level decisions TSV (old must occur exactly once)")
    parser.add_argument("--recast", help="Optional whole-verse replacement/insertion TSV")
    parser.add_argument("--out", required=True, help="Output restored JSON path")
    parser.add_argument("--no-metre", action="store_true", help="Skip Sanskrit arya metre check (for prose/other languages)")
    args = parser.parse_args()

    base = [v for v in json.loads(open(args.base_json, encoding="utf-8").read()) if v.get("kind", "v") == "v"]
    edits, bad = load_edits(args.edit_tsv)
    recasts, bad_r = load_recasts(args.recast)
    bad += bad_r

    existing_keys = {(str(v["ch"]), str(v["no"])) for v in base}
    expanded = []
    for v in base:
        expanded.append(v)
        ch, no = str(v["ch"]), str(v["no"])
        insertions = [
            k for k in recasts
            if k not in existing_keys
            and k[0] == ch
            and (
                (re.fullmatch(r"\d+[a-z]", k[1]) and k[1][:-1] == no)
                or (k[1].isdigit() and no.isdigit() and int(k[1]) == int(no) + 1)
            )
        ]
        for ins_ch, ins_no in sorted(insertions):
            expanded.append({"ch": v["ch"], "no": ins_no, "lines": [], "page": v.get("page"), "doubt": []})

    out_verses = []
    off_metre = []
    lic_list = []

    for v in expanded:
        text = v["text"] if "text" in v else " ".join(v.get("lines", []))
        key = (str(v["ch"]), str(v["no"]))
        applied = []

        for old, new, whence, note in edits.pop(key, []):
            count = text.count(old)
            if count != 1:
                print(f"ERROR {key[0]}.{key[1]}: target occurred {count} times (must be 1): {old!r}")
                bad += 1
                continue
            text = text.replace(old, new, 1)
            applied.append({"old": old, "new": new, "whence": whence, "note": note})

        if key in recasts:
            if applied:
                print(f"ERROR {key[0]}.{key[1]}: verse appears in both edit.tsv and recast.tsv")
                bad += 1
            new_full, whence, note = recasts.pop(key)
            applied = [{"old": text, "new": new_full, "whence": whence, "note": note}]
            text = new_full

        entry = {
            "ch": v["ch"],
            "no": v["no"],
            "text": text,
            "page": v.get("page"),
            "edits": applied,
        }
        if not args.no_metre:
            m = check_verse([text])
            entry["metre"] = m[0]
            if not m[0] or m[2]:
                lic = check_licence([text])
                if lic is not None:
                    entry["metre"] = "arya"
                    entry["licence"] = lic
                    lic_list.append(f"{key[0]}.{key[1]} ({lic})")
                else:
                    off_metre.append(f"{key[0]}.{key[1]} {m[0] or '-'} {m[1]}")
                    if applied:
                        print(f"WARN edited verse still out of metre: {key[0]}.{key[1]} -> {m}")
        out_verses.append(entry)

    for leftover in list(edits.keys()) + list(recasts.keys()):
        print(f"ERROR unapplied entry for missing verse: {leftover[0]}.{leftover[1]}")
        bad += 1

    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(out_verses, fh, ensure_ascii=False, indent=2)

    total_edits = sum(len(v["edits"]) for v in out_verses)
    print(
        f"verses={len(out_verses)} changes={total_edits} list_faults={bad} "
        f"licences={len(lic_list)} out_of_metre={len(off_metre)} -> {args.out}"
    )
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
