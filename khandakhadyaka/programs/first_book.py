# -*- coding: utf-8 -*-
"""first_book.py: the numbers of the Brahmasphutasiddhanta (1.15 to 1.30, 2.20 to 2.39) beside those of the handbook and of its supplement, for the epoch of the handbook."""
import json, math, sys; sys.stdout.reconfigure(encoding='utf-8')
from handbook import mean, moon_points
from sky_moon import T, L, w, AP, NO, ML
from sky_mean import ML as PL
KALPA = 4320000000; DAYS = 1577916450000
REV = {'Sun': 4320000000, 'Moon': 57753300000, 'apogee': 488105858, 'node': 232311168, 'Mars': 2296828522, 'Mercury*': 17936998984, 'Jupiter': 364226455, 'Venus*': 7022389492, 'Saturn': 146567298}
APO = {'Sun': 480, 'Mars': 292, 'Mercury': 332, 'Jupiter': 855, 'Venus': 653, 'Saturn': 41}
def elapsed(saka, months=0, tithis=0):        # BSS 1.26 to 1.30
    y = 1972947179 + saka; m = y * 12 + months; m += m * 1593300000 // 51840000000; t = m * 30 + tithis; return t - t * (1602999000000 - DAYS) // 1602999000000
N0 = elapsed(587) + 30        # by the first book the intercalary month that falls just here is still 0.0x short; 23 March 665 is a Sunday, one month later
assert N0 % 7 == 0 and (N0 + 1120) % 360 == 0; print('days of the kalpa at the epoch of the handbook', N0, 'mod 7', N0 % 7, '; (N0 + 1120) mod 360', (N0 + 1120) % 360)
def bss(D, k): return (REV[k] * (N0 + D - .25) / DAYS % 1) * 360          # sunrise at Lanka; D counts from midnight
if __name__ == '__main__':
    M = mean(0); a, n = moon_points(0, False); a2, n2 = moon_points(0, True)
    print('mean longitudes at the epoch: handbook, supplement, first book, differences first book minus handbook / minus supplement in minutes; error against the modern value (zero point from the Sun of each)')
    z = w(L(T(0)) - M['Sun']); zb = w(L(T(0)) - bss(0, 'Sun'))
    mod = {'Moon': ML(T(0)), 'apogee': AP(T(0)), 'node': NO(T(0)), **{p: sum(c * T(0) ** k for k, c in enumerate(v)) for p, v in PL.items()}, 'Sun': L(T(0))}
    H = {**M, 'apogee': a, 'node': n}; S = dict(H, apogee=a2, node=n2); S['Venus*'] = H['Venus*'] - 74 / 60
    for k in REV:
        b = bss(0, k); b = -b if k == 'node' else b
        print(f"{k:9s} {H[k] % 360:9.3f} {S[k] % 360:9.3f} {b % 360:9.3f}   {w(b - H[k]) * 60:8.1f} {w(b - S[k]) * 60:8.1f}   error: {w(H[k] + z - mod[k]) * 60:7.1f} {w(S[k] + z - mod[k]) * 60:7.1f} {w(b + zb - mod[k]) * 60:7.1f}")
    y = 1972947179 + 587; print('apogees at the epoch, first book:', {k: round(v * y / KALPA % 1 * 360, 2) for k, v in APO.items()})
    asin = lambda e: math.degrees(math.asin(e / 360)); print('greatest slow corrections, first book, minutes: Sun', round(asin(41 / 3) * 60, 1), 'Moon', round(asin(31.6) * 60, 1), {k: round(asin(v) * 60, 1) for k, v in (('Mars', 70), ('Mercury', 38), ('Jupiter', 33), ('Venus 9', 9), ('Venus 11', 11), ('Saturn', 30))})
    print('handbook: Sun 134, Moon 296, Mars', 134 * 5, 'Mercury', 268, 'Jupiter', round(134 * 16 / 7, 1), 'Venus 134, Saturn', round(134 * 4 * 15 / 14, 1), '| supplement: Sun', round(134 * 41 / 42, 1), 'Moon', round(296 * 53 / 52, 1), 'Saturn', round(134 * 4 * 15 / 14 * 4 / 5, 1))
    print('greatest fast corrections, first book, degrees:', {k: round(asin(v), 2) for k, v in (('Mars 243 2/3', 243.667), ('Mars less', 243.667 - 6.667), ('Mercury', 132), ('Jupiter', 68), ('Venus', 263), ('Venus even', 258), ('Saturn', 35))}, '| handbook: Mars 40.5, Mercury 21.5 (x 17/16 =', round(21.5 * 17 / 16, 2), '), Jupiter 11.5, Venus 46.25, Saturn 6.33')
