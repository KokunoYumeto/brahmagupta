# The handbook and the sky

[Front page](../../README.md) · [English](../english.md) · [Sanskrit](../sanskrit.md)

How good are the rules of this book? We programmed them verse by verse and compared them with modern positions of the planets. The test covers the thirty years from 665 to 695, with 3,252 moments, one every 3.37 days. What is compared is the distance of each planet from the Sun in longitude, so the zero point of the ecliptic plays no part. The table gives the usual size of the error, the root of the mean square, in degrees.

| | Handbook | With the supplement | First book |
|---|---|---|---|
| Moon | 1.43 | 1.37 | 1.36 |
| Mercury | 2.47 | 2.40 | 2.37 |
| Venus | 1.36 | 0.67 | 1.22 |
| Mars | 2.75 | 1.30 | 2.40 |
| Jupiter | 0.93 | 0.94 | 0.52 |
| Saturn | 2.01 | 0.83 | 2.12 |

For the first book we used exact Sines and repeated its two corrections until the planet no longer moved, which is how we read its verse [2.35](../../../read/chapters/ch02.md#235). Another reading changes no number by more than 0.2.

## What the corrections do

Most of the gain comes from three corrections in one verse, [S2.1](../../read/chapters/s2.md#s21). We applied them one at a time to the handbook. The new apogee of Mars, 17 degrees further on, brings its error from 2.75 to 1.45 degrees. The 74 minutes taken from the fast apogee of Venus bring it from 1.36 to 0.74. The slow correction of Saturn, made smaller by a fifth, brings it from 2.01 to 0.81. The other two corrections of the verse change little: Mercury goes from 2.47 to 2.36, Jupiter from 0.93 to 0.92.

## Venus

About 1180 Āmarāja explained the handbook and gave the reasons for its rules. For the 74 minutes of Venus he found none: "This is mere self-assertion on the part of the author. No reasoning that delights the mind can be seen in it." He adds that some people did not believe the verse was by Brahmagupta, "because it is not justified", and leaves the matter to the experts.

> एतच्च ग्रन्थकृदहमहमिकामात्रम् । न तु चित्तचमत्कारिणी काऽपि युक्तिरवगम्यते । (*Vāsanābhāṣya*, 1925, p. 57)

The sky gives the reason. In 665 the fast apogee of Venus in the handbook stood 88 minutes too far ahead, measured from the Sun. Take away 74, and 14 are left. The correction does not come from the first book, where the error is still 73 minutes. How Brahmagupta found it he does not say.

## The Moon

The supplement opens, in Pṛthūdakasvāmin's version, with the charge that Āryabhaṭa made the apogee of the Moon too fast and its node too slow ([P.1](../../read/chapters/opening.md#p1)). That is right. In 665 the handbook had the apogee 72 minutes too far forward. The node, which moves backward, was also 60 minutes too far forward, so it lagged behind. With the rules of [S1.2](../../read/chapters/s1.md#s12) and [S1.3](../../read/chapters/s1.md#s13) the errors are 13 and 5 minutes.

The Moon itself still goes wrong by almost a degree and a half. It has a second large inequality, the evection, that none of these books has. At new and full moon the evection always works against the slow correction. Modern theory gives 377.3 minutes for the greatest slow correction and 76.4 for the evection, and what is left at new and full moon is 300.9 minutes. The handbook has 296 for the greatest slow correction of the Moon, the supplement 301;42. The number was made for eclipses. At the 742 new and full moons of the thirty years the usual error is only 0.16 degrees with the handbook and 0.14 with the supplement. That is 19 and 16 minutes of time.

## How it was calculated

The positions of the planets are those of the theory VSOP87 and the Moon is that of Moshier, both as given by the program library ephem 4.2. The mean places are compared with the formulas in J. Meeus, *Astronomical Algorithms*. The midnight of Ujjayinī is taken for the longitude 75°46′ east. Our programs `handbook.py`, `first_book.py` and `sky_test.py` stand [beside this edition on GitHub](https://github.com/KokunoYumeto/brahmagupta/tree/main/khandakhadyaka/programs), so that everything can be checked. Roger Billard compared Indian astronomical books with modern positions in *L'astronomie indienne* (Paris, 1971). We have not seen what he says about this one.
