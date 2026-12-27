# -*- coding: utf-8 -*-
"""sky_test.py: handbook and supplement beside modern positions (package ephem 4.2: VSOP87, Moshier's Moon). Measure: distance from the Sun in longitude, so that the zero point plays no part."""
import json, math, sys; sys.stdout.reconfigure(encoding='utf-8'); import ephem   # pip install ephem==4.2.1
from handbook import true
E0 = 1964030.5 - 75.77 / 360   # Julian day (UT) of the midnight at Ujjayini with which 23 March 665 begins
def modern(D):
    dt = ephem.Date(E0 + D - 2415020.0); o = {}
    for n in ('Sun', 'Moon', 'Mercury', 'Venus', 'Mars', 'Jupiter', 'Saturn'):
        b = getattr(ephem, n)(); b.compute(dt, epoch=dt); o[n] = math.degrees(ephem.Ecliptic(ephem.Equatorial(b.g_ra, b.g_dec, epoch=dt), epoch=dt).lon)
    return o
def w(x): return (x + 180) % 360 - 180
def rms(v): return math.sqrt(sum(x * x for x in v) / len(v))
def run(a, b, step):
    P = ('Moon', 'Mercury', 'Venus', 'Mars', 'Jupiter', 'Saturn'); e = {(p, s): [] for p in P for s in (0, 1)}; sun = {0: [], 1: []}; D = a
    while D < b:
        m = modern(D)
        for s in (0, 1):
            h = true(D, bool(s)); sun[s].append(w(h['Sun'] - m['Sun']))
            for p in P: e[p, s].append(w(h[p] - h['Sun'] - m[p] + m['Sun']))
        D += step
    out = {}
    for p in P: out[p] = [round(rms(e[p, s]), 2) for s in (0, 1)] + [round(max(map(abs, e[p, s])), 1) for s in (0, 1)] + [round(sum(e[p, s]) / len(e[p, s]), 2) for s in (0, 1)]
    for s in (0, 1): mu = sum(sun[s]) / len(sun[s]); out[f'Sun{s}'] = [round(mu, 3), round(rms([x - mu for x in sun[s]]), 3)]
    return out
if __name__ == '__main__':
    r = run(0, 30 * 365.25, 3.37); print('665 to 695: rms handbook, rms supplement, greatest handbook, greatest supplement, mean handbook, mean supplement (degrees)')
    for k, v in r.items(): print(k, v)
    json.dump(r, open('sky_test.json', 'w', encoding='utf-8'), indent=1)
