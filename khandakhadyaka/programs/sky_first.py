# -*- coding: utf-8 -*-
"""sky_first.py: the first book's rules for the five planets (2.33 to 2.40, exact Sines) beside the modern positions, 665 to 695, with the same measure as sky_test.py. Two readings of 'repeatedly' (2.35)."""
import json, math, sys; sys.stdout.reconfigure(encoding='utf-8')
import sky_test as S
from first_book import bss, REV, APO, N0, KALPA, DAYS
s, c, asin, R = (lambda x: math.sin(math.radians(x))), (lambda x: math.cos(math.radians(x))), (lambda x: math.degrees(math.asin(max(-1, min(1, x))))), 360
Y0 = 1972947179 + 587
def apo(p, D): return APO[p] * (Y0 + D / 365.25) / KALPA % 1 * 360
def mu(e, x, a): return -asin(e / R * s(x - a))                                   # slow correction: manda epicycle e, no hypotenuse
def sg(e, k): u = e / R; return math.degrees(math.atan2(u * s(k), 1 + u * c(k)))   # fast correction with the hypotenuse
def sun(D): m = bss(D, 'Sun'); return m + mu(41 / 3, m, apo('Sun', D))
def moon(D):
    m = bss(D, 'Moon'); a = bss(D, 'apogee'); cs = sun(D) - bss(D, 'Sun'); return m + mu(31.6, m, a) + cs * 790.58 / 21600
def planet(p, D, way):
    f, m = (bss(D, 'Sun'), bss(D, p)) if p + '*' not in REV else (bss(D, p + '*'), bss(D, 'Sun')); a = apo(p, D)
    es = lambda x: {'Mars': 70, 'Mercury': 38, 'Jupiter': 33, 'Saturn': 30, 'Venus': 11 - 2 * abs(s(x - a))}[p]
    ef = lambda k: {'Mercury': 132, 'Jupiter': 68, 'Saturn': 35, 'Venus': 258 + 5 * abs(s(k)), 'Mars': None}[p]
    if p == 'Mars':
        def corr(k):                                                                 # 2.37 to 2.39
            q = k % 90; q = min(q, 90 - q); return 20 / 3 * s(q) / s(45)
        def am(k): t = corr(k); return a + (t if (k % 360 >= 270 or k % 360 < 90) else -t)
        def fe(k): return 243 + 2 / 3 - corr(k)
        k = f - m; x = m + mu(70, m, am(k)) / 2; x = x + sg(fe(f - x), f - x) / 2
        for _ in range(12):
            k = f - x; m1 = m + mu(70, x, am(k)); x = m1 + sg(fe(f - m1), f - m1)
        return x
    x = m
    for _ in range(12):
        if way == 0: m1 = m + mu(es(x), x, a); x = m1 + sg(ef(f - m1), f - m1)       # slow correction from the true planet, again and again
        else: x = m + mu(es(x), x, a)                                                # slow correction repeated by itself, then the fast one
    if way == 1: x = x + sg(ef(f - x), f - x)
    return x
if __name__ == '__main__':
    P = ('Moon', 'Mercury', 'Venus', 'Mars', 'Jupiter', 'Saturn'); E = {(p, y): [] for p in P for y in (0, 1)}; D = 0; Sn = []
    while D < 30 * 365.25:
        m = S.modern(D); su = sun(D); Sn.append(S.w(su - m['Sun']))
        for p in P:
            for y in (0, 1): x = moon(D) if p == 'Moon' else planet(p, D, y); E[p, y].append(S.w(x - su - m[p] + m['Sun']))
        D += 3.37
    out = {p: [round(S.rms(E[p, y]), 2) for y in (0, 1)] + [round(max(map(abs, E[p, y])), 1) for y in (0, 1)] for p in P}; mu0 = sum(Sn) / len(Sn); out['Sun'] = [round(mu0, 3), round(S.rms([x - mu0 for x in Sn]), 3)]
    for k, v in out.items(): print(k, v)
    json.dump(out, open('sky_first.json', 'w', encoding='utf-8'), indent=1)
