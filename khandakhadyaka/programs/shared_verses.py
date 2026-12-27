# -*- coding: utf-8 -*-
"""shared_verses.py: which verses of the Khandakhadyaka stand in the Brahmasphutasiddhanta too, word for word or nearly so. Writes text/shared_verses.json and prints the pairs."""
import difflib, json, pathlib, re, sys
sys.stdout.reconfigure(encoding='utf-8'); C = pathlib.Path(__file__).resolve().parent.parent; B = C.parent / 'text/text.json'
V = [dict(id=v['id'], sa=v['text']) for v in json.load(open(C / 'text/text.json', encoding='utf-8'))]; S = json.load(open(B, encoding='utf-8'))
def norm(s):
    s = re.sub(r'॥\s*[०-९\-–, ]*\s*॥', '', s); s = s.replace('ऽ', '').replace('ँ', 'ं'); s = re.sub(r'र्([क-ह])्\1', r'र्\1', s); s = s.replace('र्द्ध', 'र्ध').replace('विम्ब', 'बिम्ब').replace('लिप्त', 'लिप्त')
    return re.sub(r'[^\u0900-\u0963\u0970-\u097f]', '', s)
def grams(s, n=4): return {s[i:i + n] for i in range(len(s) - n + 1)}
SN = [(f"{v['ch']}.{v['no']}", norm(v['text']), v['text']) for v in S]; SG = [(i, n, grams(n), t) for i, n, t in SN]
def halves(s): p = [norm(x) for x in re.split(r'।', s)]; return [x for x in p if len(x) > 12]
out = {}
for e in V:
    n = norm(e['sa']); g = grams(n); best = sorted(((len(g & sg) / max(1, min(len(g), len(sg))), i, sn, st) for i, sn, sg, st in SG), reverse=True)[:3]
    r, i, sn, st = max(((difflib.SequenceMatcher(None, n, b[2], autojunk=False).ratio(), b[1], b[2], b[3]) for b in best), key=lambda x: x[0])
    h = []
    for k, a in enumerate(halves(e['sa'])):
        ga = grams(a); bb = sorted(((len(ga & sg) / max(1, len(ga)), i2, st2) for i2, sn2, sg, st2 in SG), reverse=True)[0]
        if bb[0] >= .72: h.append((k + 1, bb[1], round(bb[0], 2)))
    kind = 'same' if r >= .93 else 'nearly' if r >= .80 else 'half' if h else ''
    if kind: out[e['id']] = {'with': i if kind != 'half' else h[0][1], 'ratio': round(r, 3), 'kind': kind, 'halves': h}
(C / 'text/shared_verses.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8', newline='\n')
from collections import Counter
print(Counter(v['kind'] for v in out.values()), Counter((v['kind'], 'B' if k[0] == 'B' else 'S' if k[0] in 'SP' else 'M') for k, v in out.items()))
for k, v in out.items(): print(k, v['kind'], v['with'], v['ratio'], v['halves'])
