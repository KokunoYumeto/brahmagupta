# -*- coding: utf-8 -*-
"""sky_moon.py: the Sun's apogee, the Moon's apogee and node beside modern mean elements (Meeus, Astronomical Algorithms, 2nd ed., ch. 25 and 47); zero point of the handbook from the mean Sun. The day count today."""
import json, sys; sys.stdout.reconfigure(encoding='utf-8')
from handbook import *
E0 = 1964030.5 - 75.77 / 360; w = lambda x: (x + 180) % 360 - 180; out = {}
def T(D): return (E0 + 4133 / 86400 + D - 2451545) / 36525
L = lambda t: 280.46646 + 36000.76983 * t + .0003032 * t * t; PI = lambda t: L(t) - (357.52911 + 35999.05029 * t - .0001537 * t * t) + 180      # mean Sun; Sun's apogee
AP = lambda t: 83.3532465 + 4069.0137287 * t - .01032 * t * t - t ** 3 / 80053 + 180; NO = lambda t: 125.0445479 - 1934.1362891 * t + .0020754 * t * t + t ** 3 / 467441; ML = lambda t: 218.3164477 + 481267.88123421 * t - .0015786 * t * t + t ** 3 / 538841
for y in (0, 200, 400):
    D = y * 365.25; t = T(D); z = w(L(t) - mean(D)['Sun']); a1, n1 = moon_points(D, False); a2, n2 = moon_points(D, True)
    r = dict(zero=z, sun_apogee_modern=(PI(t) - z) % 360, moon_mean=w(mean(D)['Moon'] + z - ML(t)), apogee_handbook=w(a1 + z - AP(t)), apogee_supplement=w(a2 + z - AP(t)), node_handbook=w(n1 + z - NO(t)), node_supplement=w(n2 + z - NO(t))); out[665 + y] = r; print(665 + y, {k: round(v, 2) for k, v in r.items()})
json.dump(out, open('sky_moon.json', 'w', encoding='utf-8'), indent=1)
def days(saka, months, tithis):   # 1.3 to 1.6; the ghatikas of 1.6 do not touch whole numbers of the count
    s = ((saka - 587) * 12 + months) * 30 + tithis; m = s + 5; q = m - m // 14945; a = q // 976; l = s + 30 * a; x = 11 * l + 497; u = (x - x // 111573) // 703; return l - u, a, u
def jd(y, m, d): a = (14 - m) // 12; y2 = y + 4800 - a; m2 = m + 12 * a - 3; return d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - 32083
def jdg(y, m, d): a = (14 - m) // 12; y2 = y + 4800 - a; m2 = m + 12 * a - 3; return d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - y2 // 100 + y2 // 400 - 32045
true_n = jdg(2026, 12, 27) - jd(665, 3, 23); print('27 December 2026: days since the epoch', true_n, 'mod 7 =', true_n % 7, '(0 = Sunday)')
for mo in (8, 9):
    for ti in range(14, 21): r = days(1948, mo, ti); print('Saka 1948,', mo, 'months', ti, 'lunar days ->', r[0], '(intercalary', r[1], 'omitted', r[2], ')', '<==' if r[0] == true_n else '')
print('days(953,0,0)', days(953, 0, 0), 'days(786,1,11)', days(786, 1, 11))
