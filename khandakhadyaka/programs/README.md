# The calculations

Python 3. Only `sky_test.py`, `sky_first.py` and `sky_parts.py` need a library: `pip install ephem==4.2.1` (planets after VSOP87, the Moon after Moshier). Run them in this folder. Each takes a few seconds.

| Program | What it does |
| --- | --- |
| `handbook.py` | The rules for the Sun, the Moon with its apogee and node, and the five planets, verse by verse, for the handbook and with the supplement. Checks an example of Pṛthūdakasvāmin (864). |
| `sky_test.py` | Both beside modern positions, 665 to 695, measured from the Sun: the first two columns of the table in [The handbook and the sky](../read/appendices/sky.md) |
| `sky_first.py` | The same for the rules of the first book: the third column |
| `sky_parts.py` | What each correction of the supplement does alone; the times of new and full moon |
| `sky_moon.py` | The Moon's apogee and node beside modern mean values; the day count of 27 December 2026 |
| `sky_mean.py` | The mean places of the planets beside modern mean values, 499 to 1180 |
| `first_book.py` | The numbers of the *Brāhmasphuṭasiddhānta* for the epoch of the handbook, beside its own |
| `shared_verses.py` | Which verses stand in both books. Writes `../text/shared_verses.json` |
