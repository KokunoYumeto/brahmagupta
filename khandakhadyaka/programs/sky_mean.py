# -*- coding: utf-8 -*-
"""sky_mean.py: mean longitudes of the handbook (handbook, 1.7 and 2.1 to 2.5) minus modern mean longitudes (Meeus, table 31.A, equinox of date), zero point from the mean Sun."""
import json, sys; sys.stdout.reconfigure(encoding='utf-8')
from handbook import *
from sky_moon import T, L, w
ML = {'Mercury*': (252.250906, 149474.0722491, .0003035), 'Venus*': (181.979801, 58519.2130302, .00031014), 'Mars': (355.433, 19141.6964471, .00031052), 'Jupiter': (34.351519, 3036.3027748, .0002233), 'Saturn': (50.077444, 1223.5110686, .00051908)}
out = {}
for y in (499, 550, 600, 628, 650, 665, 680, 700, 864, 1180):
    D = (y - 665) * 365.25; t = T(D); M = mean(D); z = w(L(t) - M['Sun']); r = {p: round(w(M[p] + z - sum(c * t ** k for k, c in enumerate(v))) * 60, 1) for p, v in ML.items()}; out[y] = r; print(y, 'minutes of arc too far:', r)
json.dump(out, open('sky_mean.json', 'w', encoding='utf-8'), indent=1)
