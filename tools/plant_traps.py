#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""plant_traps.py: Plant secret controlled word substitutions into a reader's copy
of a witness and later score how many traps the reader detected.

This tests whether a human or AI reader is actually reading the new witness
letter by letter rather than echoing the reference text.

Usage:
    # 1. Plant traps:
    python plant_traps.py plant base.json --out-copy reader_in.tsv --out-key planted.json --count 10 --seed 1497

    # 2. Score reader output (TSV: col1='-' or Q-id, col2=ch.no, col3='old > new'):
    python plant_traps.py score planted.json reader_out.tsv
"""
import argparse
import json
import random
import re
import sys

DEFAULT_RULES = [
    ("गुणित", "विहृत"),
    ("युत", "हृत"),
    ("युक्त", "हीन"),
    ("हीन", "युक्त"),
    ("ऊन", "युत"),
    ("अधिक", "ऊनक"),
    ("पञ्च", "सप्त"),
    ("सप्त", "पञ्च"),
    ("दश", "नव"),
    ("रवि", "शशि"),
    ("शशि", "रवि"),
    ("भक्त", "गुण"),
    ("गुण", "हर"),
    ("हृत", "युत"),
    ("कोटि", "बाहु"),
    ("भुज", "कर्ण"),
    ("पूर्व", "पश्च"),
    ("वर्ग", "घन"),
    ("मूल", "वर्ग"),
    ("शोध्य", "योज्य"),
    ("चन्द्र", "सूर्य"),
    ("मध्य", "स्पष्ट"),
    ("शीघ्र", "मन्द"),
    ("मन्द", "शीघ्र"),
]


def load_rules(path: str | None) -> list[tuple[str, str]]:
    if not path:
        return DEFAULT_RULES
    rules = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        a, b = line.split("\t", 1)
        rules.append((a.strip(), b.strip()))
    return rules


def cmd_plant(args: argparse.Namespace) -> int:
    verses = json.loads(open(args.base_json, encoding="utf-8").read())
    rules = load_rules(args.rules)
    rng = random.Random(args.seed)

    eligible = [v for v in verses if v.get("kind", "v") == "v"]
    indices = list(range(len(eligible)))
    rng.shuffle(indices)

    planted = []
    altered_map = {}
    for idx in indices:
        if len(planted) >= args.count:
            break
        v = eligible[idx]
        text = v["text"] if "text" in v else " ".join(v.get("lines", []))
        candidates = [(old, new) for old, new in rules if len(re.findall(re.escape(old), text)) == 1]
        if not candidates:
            continue
        old, new = rng.choice(candidates)
        key = f"{v['ch']}.{v['no']}"
        altered_map[key] = text.replace(old, new, 1)
        planted.append({"verse": key, "old": old, "new": new, "original": text})

    with open(args.out_copy, "w", encoding="utf-8", newline="\n") as fh:
        for v in eligible:
            key = f"{v['ch']}.{v['no']}"
            text = altered_map.get(key, v["text"] if "text" in v else " ".join(v.get("lines", [])))
            fh.write(f"{key}\t{text}\n")

    with open(args.out_key, "w", encoding="utf-8") as fh:
        json.dump(planted, fh, ensure_ascii=False, indent=2)

    print(f"verses={len(eligible)} planted={len(planted)} -> {args.out_copy} (key: {args.out_key})")
    return 0


def cmd_score(args: argparse.Namespace) -> int:
    planted = json.loads(open(args.planted_json, encoding="utf-8").read())
    reports_by_verse: dict[str, list[str]] = {}
    for line in open(args.reader_tsv, encoding="utf-8"):
        cols = line.rstrip("\r\n").split("\t")
        if len(cols) < 3:
            continue
        reports_by_verse.setdefault(cols[1].strip(), []).append(cols[2].strip())

    found, missed = 0, []
    for item in planted:
        v = item["verse"]
        old, new = item["old"], item["new"]
        hits = reports_by_verse.get(v, [])
        if any((old in h or new in h) for h in hits):
            found += 1
        else:
            missed.append(f"{v} ({old} -> {new})")

    print(f"caught={found}/{len(planted)} missed={len(missed)}")
    for m in missed:
        print("  MISSED:", m)
    return 0 if not missed else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Plant and score calibration traps for witness readers.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_plant = sub.add_parser("plant", help="Generate reader copy with planted substitutions")
    p_plant.add_argument("base_json")
    p_plant.add_argument("--out-copy", required=True)
    p_plant.add_argument("--out-key", required=True)
    p_plant.add_argument("--rules", help="Optional TSV file of old<TAB>new substitution pairs")
    p_plant.add_argument("--count", type=int, default=10)
    p_plant.add_argument("--seed", type=int, default=1497)

    p_score = sub.add_parser("score", help="Score a reader TSV against planted.json")
    p_score.add_argument("planted_json")
    p_score.add_argument("reader_tsv")

    args = parser.parse_args()
    return cmd_plant(args) if args.cmd == "plant" else cmd_score(args)


if __name__ == "__main__":
    sys.exit(main())
