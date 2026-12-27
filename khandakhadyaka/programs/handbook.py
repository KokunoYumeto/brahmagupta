# -*- coding: utf-8 -*-
"""handbook.py: the rules of the Khandakhadyaka for the longitudes of the Sun, the Moon and the five planets, verse by verse.
D = number of days elapsed since the midnight with which 23 March 665 begins at Ujjayini (a real number is allowed). Angles in degrees."""
from bisect import bisect_right
R = 360.0
SUN, MOON = (35, 67, 95, 116, 129, 134), (77, 148, 209, 256, 286, 296)                                   # 1.16, 1.17: totals in minutes at 15, 30 ... 90 degrees
FAST = {'Mars': ([28, 32, 30, 31, 14, 13, 16, 9, 7], [11, 12, 10, 7, .5, -3, -12, -13, -12.5]),            # 2.8, 2.9: stretches of the fast anomaly and change of the correction
        'Mercury': ([51, 38, 31, 26, 9, 25], [13, 7, 1.5, -5, -3.5, -13]),                                    # 2.10, 2.11
        'Jupiter': ([14, 40, 36, 18, 22, 14, 20, 16], [7/3, 6, 3, 1/6, -1.5, -2, -4, -4]),                    # 2.12, 2.13
        'Venus': ([24, 39, 33, 27, 18, 13, 11, 12, 3], [10, 16, 12, 7, 1.25, -4.25, -10, -24, -8]),           # 2.14, 2.15
        'Saturn': ([20, 36, 20, 20, 20, 17, 22, 25], [2, 3, 1, 1/3, -1/3, -1, -2, -3])}                       # 2.16, 2.17
for k, (a, c) in FAST.items(): assert sum(a) == 180 and abs(sum(c)) < 1e-9, k
APOGEE = {'Mars': 110, 'Mercury': 220, 'Jupiter': 160, 'Venus': 80, 'Saturn': 240}                       # 2.6
SLOW = {'Mars': 5, 'Mercury': 2, 'Jupiter': 2 * 8 / 7, 'Venus': 1, 'Saturn': 4 * 15 / 14}                # 2.6, 2.7
def mean(D):
    s = R * (800 * D + 438) / 292207                                                                          # 1.8
    m = R * (600 * D + 417.2) / 16393 - D / 4929 / 60                                                         # 1.10
    return {'Sun': s, 'Moon': m, 'Mars': R * (D - 495.75) / 687 + D / 174259 / 60 + 2 / 3600, 'Mercury*': R * (100 * D - 2181) / 8797 + D / 71404 / 60 - 22 / 3600,   # 2.1, 2.2, 1.7
            'Jupiter': R * (D - 2112.8) / 4332 - D / 162621 + 4 / 3600, 'Venus*': R * 10 * (D - 37.25) / 2247 + (D - 712) / 77043, 'Saturn': R * (D - 2491.5) / 10766 - D / 80450 / 60 - 3 / 3600}   # 2.3, 2.4, 2.5
def moon_points(D, sup):
    if sup: return mean(D)['Moon'] - R * (110 * D + 511) / 3031, -R * (D - 354.5) / 6792                      # S1.2, S1.3
    return R * (D - 453.75) / 3232 + D / 39298 / 60 - 5 / 3600, -(R * (D - 372) / 6795 + D / 514656) + 10 / 3600   # 1.13, 1.14, 1.6
def total(tab, arc, second):                                                                                  # table of totals for arcs 0..90 in steps of 15 degrees; arc in degrees
    d = [tab[0]] + [tab[i] - tab[i - 1] for i in range(1, 6)]; i = min(5, int(arc // 15)); r = arc - 15 * i; b = d[i]
    if second and i > 0: h = (d[i - 1] - d[i]) / 2 * r / 15; b = (d[i - 1] + d[i]) / 2 - h if (d[i - 1] + d[i]) / 2 > d[i] else (d[i - 1] + d[i]) / 2 + h     # S1.4
    return sum(d[:i]) + b * r / 15
def slow(tab, kendra, second):                                                                                # correction in degrees, with sign: subtract below 6 signs (1.18)
    k = kendra % 360; q = k % 180; arc = q if q <= 90 else 180 - q; return (-1 if k < 180 else 1) * total(tab, arc, second) / 60
def fast(p, kendra, second):                                                                                  # correction in degrees, with sign: positive below 6 signs (2.8 to 2.17)
    k = kendra % 360; x = k if k <= 180 else 360 - k; L, C = FAST[p]; s = c = 0
    for j, (l, v) in enumerate(zip(L, C)):
        if x <= s + l or j == len(L) - 1:
            r = x - s; b = v
            if second and j > 0: a = C[j - 1] * l / L[j - 1]; h = (a + v) / 2; g = abs(a - v) / 2 * r / l; b = h - g if h > v else h + g                       # S2.2, S2.3
            c += b * r / l; break
        s += l; c += v
    return c if k <= 180 else -c
def true(D, sup=False):
    M = mean(D); ap = 77 if sup else 80; cs = slow(SUN, M['Sun'] - ap, sup) * (41 / 42 if sup else 1); out = {'Sun': M['Sun'] + cs}                              # S1.1, S1.5
    ma, node = moon_points(D, sup); motion = {'Moon': 790.58, 'Mars': 31.43, 'Mercury': 59.13, 'Jupiter': 4.98, 'Venus': 59.13, 'Saturn': 2.0, 'Sun': 59.13}
    cm = slow(MOON, M['Moon'] - ma, sup) * (53 / 52 if sup else 1); out['Moon'] = M['Moon'] + cm + (cs * motion['Moon'] / 21600 if sup else cs / 27)               # 1.18, S1.5
    if sup: out['Sun'] += cs * motion['Sun'] / 21600
    for p in FAST:
        m0, f = (M[p], M['Sun']) if p + '*' not in M else (M['Sun'], M[p + '*'] - (74 / 60 if sup and p == 'Venus' else 0)); a = APOGEE[p] + (17 if sup and p == 'Mars' else 10 if sup and p == 'Jupiter' else 0)   # S2.1
        ks = SLOW[p] * (4 / 5 if sup and p == 'Saturn' else 1); kf = 17 / 16 if sup and p == 'Mercury' else 1
        S = lambda x: ks * slow(SUN, x - a, sup); F = lambda x: kf * fast(p, f - x, sup)
        m1 = m0 + F(m0) / 2; m2 = m1 + S(m1) / 2; m3 = m0 + S(m2); out[p] = m3 + F(m3) + (cs * motion[p] / 21600 if sup else 0)                                  # 2.18
    out['node'] = node; return {k: v % 360 for k, v in out.items()}
if __name__ == '__main__':
    for sup in (False, True): print('supplement' if sup else 'handbook    ', {k: round(v, 3) for k, v in true(0, sup).items()})
    m = mean(72715); print('72,715 days (Prthudakasvamin 864): Sun', round(m['Sun'] % 360 * 1, 4), '= 28;38,16 =', round(28 + 38 / 60 + 16 / 3600, 4), '| Moon', round(m['Moon'] % 360, 4), '= 5 signs 17;37,31 =', round(167 + 37 / 60 + 31 / 3600, 4))
