# -*- coding: utf-8 -*-
"""sky_parts.py: what the single corrections of the supplement do; the Moon's apogee and node; the time of the syzygies. Uses handbook.py and sky_test.py."""
import math, sys; sys.stdout.reconfigure(encoding='utf-8')
import handbook as H, sky_test as S
from handbook import *
def variant(D, **k):   # one correction at a time on top of the handbook
    M = mean(D); cs = slow(SUN, M['Sun'] - k.get('sun_apogee', 80), k.get('second', False)) * k.get('sun_factor', 1); out = {'Sun': M['Sun'] + cs}
    for p in FAST:
        m0, f = (M[p], M['Sun']) if p + '*' not in M else (M['Sun'], M[p + '*'] - k.get('venus', 0) * (p == 'Venus')); a = APOGEE[p] + k.get('apo_' + p, 0); ks = SLOW[p] * k.get('slow_' + p, 1); kf = k.get('fast_' + p, 1)
        F = lambda x: kf * fast(p, f - x, k.get('second', False)); G = lambda x: ks * slow(SUN, x - a, k.get('second', False)); m1 = m0 + F(m0) / 2; m2 = m1 + G(m1) / 2; m3 = m0 + G(m2); out[p] = m3 + F(m3)
    return out
days = [i * 7.7 for i in range(int(30 * 365.25 / 7.7))]; MOD = [S.modern(D) for D in days]
def err(p, **k): return S.rms([S.w(variant(D, **k)[p] - variant(D, **k)['Sun'] - m[p] + m['Sun']) for D, m in zip(days, MOD)])
for p, ks in (('Mars', dict(apo_Mars=17)), ('Jupiter', dict(apo_Jupiter=10)), ('Venus', dict(venus=74 / 60)), ('Saturn', dict(slow_Saturn=4 / 5)), ('Mercury', dict(fast_Mercury=17 / 16))):
    print(p, 'handbook', round(err(p), 2), '| with this correction alone', round(err(p, **ks), 2), '| with second differences alone', round(err(p, second=True), 2), '| with the Sun corrected alone', round(err(p, sun_apogee=77, sun_factor=41 / 42), 2))
# the Moon's apogee and node: mean elements (Meeus, Astronomical Algorithms, ch. 47), brought to the zero point of the handbook by the Sun
off = 2.677; JD = S.E0
def mod_node(j): T = (j - 2451545) / 36525; return 125.0445479 - 1934.1362891 * T + .0020754 * T * T + T ** 3 / 467441
def mod_apo(j): T = (j - 2451545) / 36525; return 83.3532465 + 4069.0137287 * T - .01032 * T * T - T ** 3 / 80053 + 180
for y in (0, 100, 200, 300):
    D = y * 365.25; j = JD + D; c = off + (H.R * (800 * D) / 292207 % 360 - 0) * 0; am, nm = moon_points(D, False); a2, n2 = moon_points(D, True)
    z = S.w(S.modern(D)['Sun'] - true(D, True)['Sun'])                # zero point at that date, from the Sun
    print(665 + y, 'zero point', round(z, 2), '| apogee: handbook', round(S.w(am + z - mod_apo(j)), 2), 'supplement', round(S.w(a2 + z - mod_apo(j)), 2), '| node: handbook', round(S.w(nm + z - mod_node(j)), 2), 'supplement', round(S.w(n2 + z - mod_node(j)), 2))
yr = 365.2563604; T = 1 / 36525
sid = 360 / yr; pre = 360 * (1 - 365.2421897 / 365.2563604)            # precession in degrees a sidereal year
a_mod = 4069.0137287 / 36525 * yr - pre; n_mod = -1934.1362891 / 36525 * yr - pre; Y = 1577917800; ya = Y / 4320000
print('motion in a sidereal year, degrees: apogee modern', round(a_mod, 4), "Aryabhata's midnight numbers", round(488219 / 4320000 * 360, 4), 'supplement', round((H.R * 800 * ya / 292207 * 0) + (mean(ya)['Moon'] - mean(0)['Moon'] - 360 * 110 * ya / 3031), 4), 'BSS', round(488105858 / 4320000000 * 360, 4))
print('node modern', round(n_mod, 4), 'midnight numbers', round(-232226 / 4320000 * 360, 4), 'supplement', round(-360 * ya / 6792, 4), 'BSS', round(-232311168 / 4320000000 * 360, 4))
# syzygies 665-695
def elong(o): return S.w(o['Moon'] - o['Sun'])
E = {0: [], 1: []}; D = 0
while D < 30 * 365.25:
    m = S.modern(D); e = (m['Moon'] - m['Sun']) % 180; D += (180 - e) / 12.19 if e > 1e-6 else 0
    for _ in range(4): m = S.modern(D); e = S.w(2 * (m['Moon'] - m['Sun'])) / 2; D -= e / 12.19
    for s in (0, 1): h = true(D, bool(s)); x = S.w(2 * (h['Moon'] - h['Sun'])) / 2; E[s].append(x)
    D += 10
print(len(E[0]), 'syzygies; error of the distance Moon to Sun, rms degrees: handbook', round(S.rms(E[0]), 3), 'supplement', round(S.rms(E[1]), 3), '| in hours', round(S.rms(E[0]) / 12.19 * 24, 2), round(S.rms(E[1]) / 12.19 * 24, 2), '| mean', round(sum(E[0]) / len(E[0]), 3), round(sum(E[1]) / len(E[1]), 3))
