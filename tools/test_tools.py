#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_tools.py: Self-contained verification suite for the standalone method tools."""
import json
import pathlib
import subprocess
import sys
import tempfile

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
PY = sys.executable


def run_tool(script: str, *args: str) -> subprocess.CompletedProcess:
    cmd = [PY, "-I", "-B", "-X", "utf8", str(TOOLS_DIR / script), *args]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    return res


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        td = pathlib.Path(tmp)

        # Synthetic two-witness dataset with one corrupted verse (20.19) and one clean verse (1.1)
        w_a = [
            {
                "ch": 1,
                "no": 1,
                "page": 1,
                "lines": [
                    "जयति प्रणतसुरासुरमौलिगरत्नप्रभाछुरितपादः ।",
                    "कर्त्ता जगदुत्पत्तिस्थितिविलयानां महादेवः ॥ १ ॥",
                ],
            },
            {
                "ch": 20,
                "no": 19,
                "page": 358,
                "lines": [
                    "गुरुषष्ट्येकानिघटीद्विगुणान्येकांगुलानि संख्या स्यात् ।",
                    "द्राविंशतिरार्याणां छन्दश्चित्युत्तरोऽध्यायः ॥ १९ ॥",
                ],
            },
            {
                "ch": 2,
                "no": 7,
                "page": 25,
                "lines": [
                    "भूमीन्द्रियेषवो रसनगर्तवश्चन्द्रशीतकरवसवः ।",
                    "शरवसुनन्दाः सागररुद्रशशाङ्का नवाङ्कार्काः ॥ ७ ॥",
                ],
            },
            {
                "ch": 12,
                "no": 14,
                "page": 180,
                "lines": [
                    "कालगुणितं प्रमाणं फलभक्तं व्येकगुणहतं कालः ।",
                    "स्वफलयुतरूपभक्तं मूलफलैक्यं भवति मूलम् ॥ १४ ॥",
                ],
            },
        ]
        w_b = [
            w_a[0],
            {
                "ch": 20,
                "no": 19,
                "page": 651,
                "lines": [
                    "गुरुषष्ट्यैका विघटी द्विगुणा व्येकाङ्गुलानि संख्याध्वा ।",
                    "विंशतिरार्या विंशश्छन्दश्चित्युत्तरोऽध्यायः ॥ २० ॥",
                ],
            },
            {
                "ch": 2,
                "no": 7,
                "page": 40,
                "lines": [
                    "रूपेन्द्रियेषवो रसनगर्तवश्चन्द्रशीतकरवसवः ।",
                    "वसुशरनन्दाः सागररुद्रशशाङ्का नवागार्काः ॥ ७ ॥",
                ],
            },
            w_a[3],
        ]

        pa = td / "w_a.json"
        pb = td / "w_b.json"
        pa.write_text(json.dumps(w_a, ensure_ascii=False), encoding="utf-8")
        pb.write_text(json.dumps(w_b, ensure_ascii=False), encoding="utf-8")

        # 1. Test check_metre.py
        r = run_tool("check_metre.py", str(pa))
        assert r.returncode == 0 and "clean=4" in r.stdout, (r.returncode, r.stdout, r.stderr)
        print("PASS check_metre.py:", r.stdout.strip())

        # 2. Test compare_witnesses.py
        diff_out = td / "differ.tsv"
        r = run_tool("compare_witnesses.py", str(pa), str(pb), "--out", str(diff_out))
        assert r.returncode == 0 and "diff_verses=2" in r.stdout, (r.returncode, r.stdout, r.stderr)
        print("PASS compare_witnesses.py:", r.stdout.strip())

        # 3. Test plant_traps.py (plant + score)
        copy_tsv = td / "reader_in.tsv"
        key_json = td / "planted.json"
        r = run_tool(
            "plant_traps.py", "plant", str(pa),
            "--out-copy", str(copy_tsv), "--out-key", str(key_json),
            "--count", "2", "--seed", "42",
        )
        assert r.returncode == 0, (r.returncode, r.stdout, r.stderr)
        planted = json.loads(key_json.read_text(encoding="utf-8"))
        assert len(planted) >= 1
        # Simulate a reader catching every planted trap
        reader_out = td / "reader_out.tsv"
        reader_out.write_text(
            "\n".join(f"-\t{p['verse']}\t{p['new']} > {p['old']}\tsure\t" for p in planted) + "\n",
            encoding="utf-8",
        )
        r2 = run_tool("plant_traps.py", "score", str(key_json), str(reader_out))
        assert r2.returncode == 0 and f"caught={len(planted)}/{len(planted)}" in r2.stdout, (r2.stdout, r2.stderr)
        print("PASS plant_traps.py:", r.stdout.strip(), "|", r2.stdout.strip())

        # 4. Test apply_edits.py (valid edit + recast insertion + duplicate-target rejection)
        ed_tsv = td / "edit.tsv"
        ed_tsv.write_text(
            "20\t19\tगुरुषष्ट्येकानिघटीद्विगुणान्येकांगुलानि संख्या स्यात्\tगुरुषष्ट्यैका विघटी द्विगुणा व्येकाङ्गुलानि संख्याध्वा\tms66\trestored from witness B\n"
            "20\t19\tद्राविंशतिरार्याणां\tविंशतिरार्या विंशश्\tms66\t20 arya verses\n",
            encoding="utf-8",
        )
        rec_tsv = td / "recast.tsv"
        rec_tsv.write_text(
            "20\t19a\tजयति प्रणतसुरासुरमौलिगरत्नप्रभाछुरितपादः । कर्त्ता जगदुत्पत्तिस्थितिविलयानां महादेवः ॥\ttest\tsynthetic insertion test\n",
            encoding="utf-8",
        )
        out_json = td / "restored.json"
        r = run_tool("apply_edits.py", str(pa), str(ed_tsv), "--recast", str(rec_tsv), "--out", str(out_json))
        assert r.returncode == 0 and "verses=5" in r.stdout and "list_faults=0" in r.stdout, (r.stdout, r.stderr)
        print("PASS apply_edits.py (clean):", r.stdout.strip())

        # Verify apply_edits.py catches ambiguous target (matches != 1)
        bad_tsv = td / "bad_edit.tsv"
        bad_tsv.write_text("1\t1\tअ\tआ\ttest\tnon-existent target\n", encoding="utf-8")
        r_bad = run_tool("apply_edits.py", str(pa), str(bad_tsv), "--out", str(td / "bad.json"))
        assert r_bad.returncode == 1 and "occurred 0 times" in r_bad.stdout, (r_bad.returncode, r_bad.stdout)
        print("PASS apply_edits.py (rejection test): caught non-matching target cleanly.")

    print("ALL METHOD TOOLS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
