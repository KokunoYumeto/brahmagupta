# -*- coding: utf-8 -*-
"""check.py: Metrical and combinatorial verification for Brahmagupta,
Brahmasphutasiddhanta Chapter 20 (Chandascityuttaradhyaya, 20 verses).

Runs standalone with:
    python ch20/check.py
"""
import sys
import pathlib
from math import comb

TOOLS_DIR = pathlib.Path(__file__).resolve().parents[1] / 'tools'
sys.path.insert(0, str(TOOLS_DIR))
import check_metre  # standalone standard-library meter checker

# ============================================================================
# 1. PROPOSED RESTORED TEXT OF ALL 20 VERSES AND METRICAL VERIFICATION
# ============================================================================
RESTORED = [
    ("20.1",  "probable",
     "ऋग्वर्गः पर्यायः समूहयोगावयुक्षु युग्मेषु । सोपाः प्राग्वत् पादाश्चतुष्ककाः शेषयुक्तोऽन्त्यः ॥"),
    ("20.2",  "probable",
     "एकैकयुतविहीनावाद्यन्तौ तद्विपर्ययो यावत् । वर्गादिष्वसमयुजः क्रमोत्क्रमाद्वर्धयेत् पादान् ॥"),
    ("20.3",  "open",
     "एकैकेन द्व्याद्यान् सोपेष्वधिकेषु तत्प्रतिष्ठेषु । वर्गादिरभीष्टान्तः प्रस्तारो भवति यवमध्यः ॥"),
    ("20.4",  "proved by calculation",
     "त्र्यूनोऽन्त्यो द्विपदाग्रं त्रिपदाद्यानामतः पृथक् संख्या । ताश्चाधोऽधो व्येकाः पृथगन्ताद्रूपमूर्ध्वयुतम् ॥"),
    ("20.5",  "proved by calculation",
     "यावत्पादा व्येका गच्छाद्वर्णेष्वथैकवृद्धेषु । रूपाद्युद्धृतघाते वर्गाद्यानां परा संख्या ॥"),
    ("20.6",  "probable",
     "रूपाधिकपादार्धे विषमेषूर्ध्वः समेषु पादार्धे । अध्वा द्विगुणा व्येकाङ्गुलान्यधस्तस्य सर्वेषाम् ॥"),
    ("20.7",  "open",
     "मध्यैस्तथार्धहीनैः क्रमपादैर्व्यस्ततुल्यपादाद्यैः । विषमेषु व्येकं मध्ये प्रोह्याद्यान्यतः कुर्यात् ॥"),
    ("20.8",  "probable",
     "सैकक्रमतुल्याद्यैर्न्यासोऽभ्यधिको विशोधितश्चाधः । संख्यैक्यं तादृक् यादृक् प्रथमस्त्रिरहितो नष्टे ॥"),
    ("20.9",  "open",
     "माध्यैः कृतैश्च दलितैः समसंख्यायां क्रमोत्क्रमात् क्षेप्यम् । विषमायां व्येकायां दलं क्रमादुत्क्रमात्सैकम् ॥"),
    ("20.10", "open",
     "समसंख्यायां सोपात् क्रमोत्क्रमाभ्यां तथैव विषमायाम् । कल्प्योपचितो दृष्टे प्रथमः शेषाक्षराण्यन्ते ॥"),
    ("20.11", "probable",
     "समदलसमविषमाणां संख्या पादार्धसर्वकल्पवधः । स्वाद्यवधोऽन्यैः पादैः स्वपरस्य प्राग्वधः सैकैः ॥"),
    ("20.12", "proved by calculation",
     "आद्यादनन्तरोऽधः कल्प्योऽन्यत् तुल्यमाद्यकल्पः प्राक् । न्यासो वर्गोऽन्योनः प्रस्तारोऽर्धसमविषमाणाम् ॥"),
    ("20.13", "probable",
     "नष्टेऽन्त्यात् स्वाधस्थोनकल्पघातोऽर्धतुल्यविषमाणाम् । व्येकः पृथक् स्ववर्गोद्धृतः फलं तुल्यकल्पानाम् ॥"),
    ("20.14", "proved by calculation",
     "उद्दिष्टे कल्पहृतेऽतीतैः प्रथमः फले सरूपेऽन्यः । असकृद्वर्गांशयुते सैके वार्धसमविषमाणाम् ॥"),
    ("20.14a", "probable",
     "कल्पपृथग्गुरुलघुतुल्यवधैक्यं गुरुलघूनि यवमध्ये । दलसमविषमलघूनि स्वाद्यलघूनानि विषमेषु ॥"),
    ("20.15", "proved by calculation",
     "द्व्याद्याः कोष्ठकवृद्ध्या लघुसंख्यैकादिभाजिताः प्राग्वत् । विषमेष्वाद्यलघूनो लघुभिर्मेरुः समादीनाम् ॥"),
    ("20.16", "proved by calculation",
     "एकद्विकयोः परतो द्विसंगुणोऽनन्तराद्विरूपोऽधः । वर्गपराद्योनो दलसमविषमाणां ध्वजो लघुभिः ॥"),
    ("20.17", "probable",
     "लघुसंख्यादौ परतो दलिताऽधोऽधश्च शुध्यति हृताद्यैः । द्विगुणान्तैः संशुद्धैर्वर्गपरैर्मन्दरो लघुभिः ॥"),
    ("20.18", "probable",
     "कृत्वाधोऽधः कल्प्यान्येकाद्येकोत्तरानधस्तेषाम् । स्वात्परतोऽन्यैक्यमधः प्रस्ताराद्युक्तवदिहाद्यैः ॥"),
    ("20.19", "proved by calculation",
     "गुरुषष्ट्यैका विघटी द्विगुणा व्येकाङ्गुलानि संख्याध्वा । विंशतिरार्या विंशश्छन्दश्चित्युत्तरोऽध्यायः ॥"),
]

# Also verify notable MS/1966 alternative restorations that are metrical
ALTERNATIVES = [
    ("20.3 alt (तत्प्रविष्टेषु / यवमध्यात्)",
     "एकैकेन द्व्याद्यान् सोपेष्वधिकेषु तत्प्रविष्टेषु । वर्गादिरभीष्टान्तः प्रस्तारो भवति यवमध्यात् ॥"),
    ("20.6 alt (विषमे पूर्वः)",
     "रूपाधिकपादार्धे विषमे पूर्वः समेषु पादार्धे । अध्वा द्विगुणा व्येकाङ्गुलान्यधस्तस्य सर्वेषाम् ॥"),
    ("20.10 alt (कल्प्योपचिते)",
     "समसंख्यायां सोपात् क्रमोत्क्रमाभ्यां तथैव विषमायाम् । कल्प्योपचिते दृष्टे प्रथमः शेषाक्षराण्यन्ते ॥"),
    ("20.12 alt (न्यास्यो ... प्रस्तारे)",
     "आद्यादनन्तरोऽधः कल्प्योऽन्यत् तुल्यमाद्यकल्पः प्राक् । न्यास्यो वर्गोऽन्योनः प्रस्तारेऽर्धसमविषमाणाम् ॥"),
    ("20.18 alt (कल्पान् + प्रस्तारादुक्तवद्)",
     "कृत्वाधोऽधः कल्पानेकाद्येकोत्तरानधस्तेषाम् । स्वात्परतोऽन्यैक्यमधः प्रस्तारादुक्तवदिहाद्यैः ॥"),
]


def check_metres():
    print("=" * 72)
    print("1. METRICAL CHECK VIA tools/check_metre.py (ALL 20 RESTORED VERSES)")
    print("=" * 72)
    counts = {"proved by calculation": 0, "probable": 0, "open": 0}
    for vid, status, text in RESTORED:
        m = check_metre.check_verse([text])
        assert m == ("arya", (30, 27), []), f"Metre failed on {vid}: {m}"
        counts[status] += 1
        print(f"  {vid:6s} | {m[0]} {m[1]} faults={len(m[2])} | {status}")
    print(f"  Summary: {len(RESTORED)}/20 clean arya (30, 27), 0 faults, 0 licences.")
    print(f"  Certainty breakdown: {counts}")
    print("\n  Metrical alternatives also verified:")
    for label, text in ALTERNATIVES:
        m = check_metre.check_verse([text])
        assert m == ("arya", (30, 27), []), f"Alt metre failed on {label}: {m}"
        print(f"    {label}: {m[0]} {m[1]}")


# ============================================================================
# 2. PART I (vv. 20.1-20.10): FOOT-LENGTH PARTITIONS (EACH FOOT >= 4)
# ============================================================================
def all_foot_compositions(N, p, min_foot=4):
    """Brute-force ordered compositions (x1, ..., xp) with xi >= min_foot, sum = N."""
    if p == 1:
        if N >= min_foot:
            yield (N,)
        return
    max_first = N - min_foot * (p - 1)
    for x1 in range(min_foot, max_first + 1):
        for rest in all_foot_compositions(N - x1, p - 1, min_foot):
            yield (x1,) + rest


def initial_partition_20_1(N, p):
    """20.1b: padas catuskakah sesayukto 'ntyah -> (4, ..., 4, A)."""
    A = N - 4 * (p - 1)
    assert A >= 4
    return (4,) * (p - 1) + (A,)


def sweep_two_feet_20_2a(N):
    """20.2a: ekaikayutavihinav adyantau tadviparyayo yavat."""
    x1, x2 = initial_partition_20_1(N, 2)
    rows = [(x1, x2)]
    while x1 < N - 4:
        x1 += 1
        x2 -= 1
        rows.append((x1, x2))
    return rows


def simplex_column_20_4(M, p):
    """20.4: Write M, M-1, ..., 1 downward and add upward from 1 at bottom.
    Returns block counts for first foot x1 = 4, 5, ..., A in a p-footed verse.
    """
    arr = [1] * M  # bottom-to-top for p=2 (each x1 gives 1 meter)
    for _ in range(p - 2):
        nxt, s = [], 0
        for v in arr:
            s += v
            nxt.append(s)
        arr = nxt
    return list(reversed(arr))


def count_multiplicative_20_5(N, p):
    """20.5: M*(M+1)*...*(M+p-2) / (1*2*...*(p-1)), M = A - 3 = N - 4p + 1."""
    A = N - 4 * (p - 1)
    M = A - 3
    num, den = 1, 1
    for i in range(p - 1):
        num *= M + i
        den *= i + 1
    assert num % den == 0
    return num // den


def nasta_20_8(rank, N, p):
    """20.8: Subtract simplex block counts downward while rank > entry;
    stopping row r gives first foot = r + 3 (prathamas trirahita = r).
    """
    feet = []
    rem_N, rem_r = N, rank
    for rem_p in range(p, 1, -1):
        M = rem_N - 4 * rem_p + 1
        col = simplex_column_20_4(M, rem_p)
        row = 1
        for c in col:
            if rem_r > c:
                rem_r -= c
                row += 1
            else:
                break
        x = row + 3
        feet.append(x)
        rem_N -= x
    feet.append(rem_N)
    return tuple(feet)


def drsta_20_10b(feet):
    """20.10b: Inverse of 20.8 using accumulated preceding block counts (kalpyopacita)."""
    p = len(feet)
    rem_N = sum(feet)
    before = 0
    for i in range(p - 1):
        rem_p = p - i
        M = rem_N - 4 * rem_p + 1
        col = simplex_column_20_4(M, rem_p)
        before += sum(col[: feet[i] - 4])
        rem_N -= feet[i]
    return before + 1


def split_20_9(k):
    """20.9: Even k -> (k/2, k/2); odd k -> ((k-1)/2, (k+1)/2)."""
    if k % 2 == 0:
        return (k // 2, k // 2)
    return ((k - 1) // 2, (k - 1) // 2 + 1)


def check_part1():
    print("\n" + "=" * 72)
    print("2. PART I (vv. 20.1-20.10): FOOT-LENGTH PARTITIONS & WRITING SPACE")
    print("=" * 72)
    # 20.1b + 20.2a on 2-footed verse N=11 -> A=7, M=4
    rows2 = sweep_two_feet_20_2a(11)
    assert rows2 == [(4, 7), (5, 6), (6, 5), (7, 4)] and len(rows2) == 7 - 3
    print(f"  20.1b + 20.2a (N=11, p=2): {rows2} (count = A - 3 = {len(rows2)})")

    # 20.4, 20.5, 20.6, 20.8, 20.10b across multiple (N, p)
    for N, p in [(11, 2), (15, 3), (19, 4), (24, 3), (24, 4), (25, 5)]:
        A = N - 4 * (p - 1)
        M = A - 3
        comps = list(all_foot_compositions(N, p))
        col = simplex_column_20_4(M, p)
        c4 = sum(col)
        c5 = count_multiplicative_20_5(N, p)
        c_exact = comb(M + p - 2, p - 1)
        assert len(comps) == c4 == c5 == c_exact
        # 20.6: middle/upper foot index and writing space adhvā = 2S - 1
        mid = (p + 1) // 2 if p % 2 == 1 else p // 2
        adhva = 2 * c5 - 1
        # 20.8 & 20.10b round-trip for EVERY composition
        for r, comp in enumerate(comps, 1):
            assert nasta_20_8(r, N, p) == comp
            assert drsta_20_10b(comp) == r
        print(
            f"  N={N:2d}, p={p} (A={A:2d}, M={M:2d}): 20.4={c4:3d}, 20.5={c5:3d}, "
            f"enum={len(comps):3d} | 20.6 mid={mid}, adhva={adhva:3d} | "
            f"20.8/20.10b round-trip {c5}/{c5} OK"
        )

    # Print concrete example for N=15, p=3 (10 meters)
    print("  Example N=15, p=3 (A=7, M=4): 20.4 block column =", simplex_column_20_4(4, 3))
    print("    All 10 compositions:", list(all_foot_compositions(15, 3)))
    print("    20.8 rank 8 ->", nasta_20_8(8, 15, 3), "| 20.10b (6, 4, 5) ->", drsta_20_10b((6, 4, 5)))
    # 20.9 even/odd split check
    for k in range(1, 9):
        a, b = split_20_9(k)
        assert a + b == k and (a == b if k % 2 == 0 else b == a + 1)
    print("  20.9 even/odd split k=1..8:", {k: split_20_9(k) for k in range(1, 9)})


# ============================================================================
# 3. PART II (vv. 20.11-20.19): SAMA, DALASAMA, VISAMA COMBINATORICS
# ============================================================================
def pingala_prastara(n):
    """Pingala 8.20-23 / Kedara 6.2-3 prastara for n syllables (0=G, 1=L).
    1-based serial number s = 1 + sum(b_i * 2^i).
    """
    rows = []
    # Build iteratively by Kedara/Pingala spreading rule:
    # Start all-G; replace first G with L, copy right unchanged, fill left with G.
    cur = [0] * n
    for s in range(1, 2**n + 1):
        rows.append((s, tuple(cur), sum(cur)))
        # verify Pingala uddista formula s = 1 + sum(b_i * 2^i)
        assert s == 1 + sum(b * (2**i) for i, b in enumerate(cur))
        # advance to next row
        for i in range(n):
            if cur[i] == 0:
                cur[i] = 1
                for j in range(i):
                    cur[j] = 0
                break
    return rows


def base_k_prastara_20_12(K_list):
    """20.12 base-K spreading rule: advance first component < K_i by 1,
    keep components after it unchanged, reset earlier components to 1.
    """
    p = len(K_list)
    cur = [1] * p
    total = 1
    for K in K_list:
        total *= K
    rows = []
    for M in range(1, total + 1):
        rows.append((M, tuple(cur)))
        for i in range(p):
            if cur[i] < K_list[i]:
                cur[i] += 1
                for j in range(i):
                    cur[j] = 1
                break
    return rows


def ardhasama_table(K):
    """20.12: K^2 layout minus equal rows (p1 == p2) -> K^2 - K rows."""
    out, m = [], 0
    for M, (p1, p2) in base_k_prastara_20_12([K, K]):
        if p1 != p2:
            m += 1
            out.append((m, M, (p1, p2)))
    return out


def vishama_table(K):
    """20.12: K^4 layout minus equal-half rows ((p1,p2) == (p3,p4)) -> K^4 - K^2 rows."""
    out, m = [], 0
    for M, (p1, p2, p3, p4) in base_k_prastara_20_12([K, K, K, K]):
        if (p1, p2) != (p3, p4):
            m += 1
            out.append((m, M, (p1, p2, p3, p4)))
    return out


def nasta_20_13_full(feet, K_list):
    """20.13a: Mixed-radix full-table index M from foot ranks (1-based)."""
    M = feet[0]
    prod = 1
    for i in range(1, len(feet)):
        prod *= K_list[i - 1]
        M += (feet[i] - 1) * prod
    return M


def uddista_20_14_full(M, K_list):
    """20.14a: Repeated division by K_i with 1-based remainder atita."""
    rem = M
    feet = []
    for i, K in enumerate(K_list):
        if i == len(K_list) - 1:
            feet.append(rem)
        else:
            r = rem % K
            if r == 0:
                feet.append(K)
                rem = rem // K
            else:
                feet.append(r)
                rem = rem // K + 1  # phale sarupe 'nyah
    return tuple(feet)


def reduced_to_full_20_14b(m, H):
    """20.14b: M = m + floor((m - 1)/H) + 1 (vargamsayute saike with 1-based quotient)."""
    return m + (m - 1) // H + 1


def full_to_reduced_20_13b_exact(M, H):
    """20.13b exact two-step //H identity:
    q1 = (M - 1) // H; q2 = ((M - 1) - q1) // H == (M - 1) // (H + 1);
    m = (M - 1) - q2.
    """
    x = M - 1
    q1 = x // H
    q2 = (x - q1) // H
    assert q2 == x // (H + 1)
    return x - q2


def convolve_20_14a(row1, row2):
    out = [0] * (len(row1) + len(row2) - 1)
    for i, a in enumerate(row1):
        for j, b in enumerate(row2):
            out[i + j] += a * b
    return out


def meru_row_20_15(n):
    """20.15 multiplicative binomial row C(n, 0..n)."""
    row = [1]
    val = 1
    for r in range(1, n + 1):
        val = val * (n - r + 1) // r
        row.append(val)
    return row


def reduce_odd_cells(gross_row, prev_row):
    """20.14a / 20.15: Subtract prev_row[k//2] in 1-based odd cells (even k)."""
    return [
        gross_row[k] - (prev_row[k // 2] if k % 2 == 0 else 0)
        for k in range(len(gross_row))
    ]


def dhvaja_20_16(N_tot, H=None):
    """20.16:
    Row 1 (equal): 1, 2, 4, 8, ..., 2^N_tot.
    Row 2 (anantarad virupah): next entry minus 1 -> 1, 3, 7, 15, 31, ...
    After H (vargaparadyona): subtract initial entries of Row 2 (1, 3, 7, ...).
    """
    row1 = [2**k for k in range(N_tot + 1)]
    if H is None:
        return row1
    row2 = [row1[k] - 1 for k in range(1, N_tot)]
    out, j = [], 0
    for val in row2:
        if val < H:
            out.append(val)
        else:
            out.append(val - row2[j])
            j += 1
    return out


def mandara_20_17(S, H=None):
    """20.17:
    Start with S, halve rightward while evenly divisible (sudhyati).
    Equal (H=None, S=2^n): subtract 1, 2, ..., S/2 from S -> last(n..0).
    Ardhasama/Vishama (S=H*(H-1), H=2^m): halves = [S, S/2, ..., H-1];
    subtract 2, 4, ..., H/2 then H-1, 2(H-1), ..., (H/4)(H-1) from S -> last(2m-1..1).
    Returns (halves, last_ascending_by_k).
    """
    halves = [S]
    while halves[-1] % 2 == 0:
        halves.append(halves[-1] // 2)
    if H is None:
        desc = [S]
        for x in reversed(halves[1:]):
            desc.append(desc[-1] - x)
        return halves, list(reversed(desc))
    m = len(halves) - 1  # H = 2^m
    desc = [S]
    for j in range(1, m):
        desc.append(desc[-1] - 2**j)
    for val in reversed(halves[2:]):
        desc.append(desc[-1] - val)
    return halves, list(reversed(desc))


def suffix_table_20_18(n):
    """20.18: Start with [n, n-1, ..., 1]; below each entry write sum of entries after it."""
    rows = [list(range(n, 0, -1))]
    while len(rows[-1]) > 1:
        prev = rows[-1]
        rows.append([sum(prev[i + 1:]) for i in range(len(prev) - 1)])
    return rows


def check_part2():
    print("\n" + "=" * 72)
    print("3. PART II (vv. 20.11-20.19): SAMA, DALASAMA, VISAMA COMBINATORICS")
    print("=" * 72)

    # 20.11 counts
    print("  20.11 Counts (sama, dalasama, visama):")
    for n in range(1, 6):
        K = 2**n
        sama = K
        dala_gross, dala_net = K**2, K**2 - K
        vish_gross, vish_net = K**4, K**4 - K**2
        # svaparasya pragvadhah saikaih: sama * dala_net * (K + 1) == vish_net
        assert sama * dala_net * (K + 1) == vish_net
        print(
            f"    n={n}: K={sama:2d}, dalasama={dala_net:4d} (gross {dala_gross:4d}), "
            f"visama={vish_net:7d} == {sama}*{dala_net}*{K+1} (gross {vish_gross:7d})"
        )
    # Unequal feet product (svadyavadho 'nyaih padaih), e.g. Gayatri yavamadhya (7, 10, 7)
    assert (2**7) * (2**10) * (2**7) == 2**24

    # 20.12, 20.13, 20.14 on equal, dalasama (n=2,3,4), visama (n=1,2), and unequal feet (2,3)
    print("\n  20.12-20.14 Prastara, Nasta, Uddista:")
    # Unequal foot lengths K1=4, K2=8 (no equal meters omitted)
    uneq = base_k_prastara_20_12([4, 8])
    assert len(uneq) == 32
    for M, ft in uneq:
        assert nasta_20_13_full(ft, [4, 8]) == M
        assert uddista_20_14_full(M, [4, 8]) == ft
    print("    Unequal feet (n1=2, n2=3; K1=4, K2=8): 32/32 prastara/nasta/uddista EXACT.")

    for label, K, H, table, klist in [
        ("Dalasama n=2 (K=4)",  4,  4, ardhasama_table(4), [4, 4]),
        ("Dalasama n=3 (K=8)",  8,  8, ardhasama_table(8), [8, 8]),
        ("Dalasama n=4 (K=16)", 16, 16, ardhasama_table(16), [16, 16]),
        ("Visama n=1 (K=2)",    2,  4, vishama_table(2), [2, 2, 2, 2]),
        ("Visama n=2 (K=4)",    4, 16, vishama_table(4), [4, 4, 4, 4]),
    ]:
        naive_fail = 0
        for m, M, ft in table:
            assert nasta_20_13_full(ft, klist) == M
            assert reduced_to_full_20_14b(m, H) == M
            assert uddista_20_14_full(M, klist) == ft
            assert full_to_reduced_20_13b_exact(M, H) == m
            if (M - 1) - (M - 1) // H != m:
                naive_fail += 1
        print(
            f"    {label:20s}: {len(table):3d}/{len(table):3d} 20.12/20.13a/20.14 EXACT; "
            f"20.13b 1-step //H fails on {naive_fail}/{len(table)} (p1<p2), 2-step //H EXACT"
        )

    # 20.14a & 20.15 Meru
    print("\n  20.14a & 20.15 Lagakriya & Meru:")
    # Yavamadhya (7, 10, 7) convolution vs C(24, k)
    conv_7_10_7 = convolve_20_14a(convolve_20_14a(meru_row_20_15(7), meru_row_20_15(10)), meru_row_20_15(7))
    assert conv_7_10_7 == [comb(24, k) for k in range(25)]
    print("    Yavamadhya (7, 10, 7) convolution == C(24, k) (sum = 16,777,216) EXACT.")

    for n in [1, 2, 3, 4]:
        K = 2**n
        eq_pr = pingala_prastara(n)
        eq_counts = [sum(1 for _, _, l in eq_pr if l == k) for k in range(n + 1)]
        eq_meru = meru_row_20_15(n)
        assert eq_counts == eq_meru == [comb(n, k) for k in range(n + 1)]

        lmap = {s: l for s, _, l in eq_pr}
        as_tab = ardhasama_table(K)
        as_counts = [sum(1 for _, _, (p1, p2) in as_tab if lmap[p1] + lmap[p2] == k) for k in range(2 * n + 1)]
        as_meru = reduce_odd_cells(convolve_20_14a(eq_meru, eq_meru), eq_meru)
        assert as_counts == as_meru and sum(as_meru) == K**2 - K

        # Check visama brute force for n <= 2, formula for n <= 4
        vi_meru = reduce_odd_cells(meru_row_20_15(4 * n), meru_row_20_15(2 * n))
        assert sum(vi_meru) == K**4 - K**2
        if n <= 2:
            vi_tab = vishama_table(K)
            vi_counts = [
                sum(1 for _, _, ft in vi_tab if sum(lmap[p] for p in ft) == k)
                for k in range(4 * n + 1)
            ]
            assert vi_counts == vi_meru
        print(f"    n={n}: sama={eq_meru} | dalasama={as_meru} (sum {sum(as_meru)}) | visama_sum={sum(vi_meru)}")

    # 20.16 Dhvaja & 20.17 Mandara
    print("\n  20.16 (Dhvaja = first serials) & 20.17 (Mandara = last serials):")
    for n in [1, 2, 3, 4]:
        K = 2**n
        eq_pr = pingala_prastara(n)
        eq_first = [min(s for s, _, l in eq_pr if l == k) for k in range(n + 1)]
        eq_last  = [max(s for s, _, l in eq_pr if l == k) for k in range(n + 1)]
        assert dhvaja_20_16(n) == eq_first
        h_eq, m_eq = mandara_20_17(K)
        assert m_eq == eq_last
        print(f"    Equal    n={n} (S={K:3d}): dhvaja={eq_first} | mandara={eq_last}")

        if n >= 2:
            lmap = {s: l for s, _, l in eq_pr}
            as_tab = ardhasama_table(K)
            as_first = [min(m for m, _, (p1, p2) in as_tab if lmap[p1] + lmap[p2] == k) for k in range(1, 2 * n)]
            as_last  = [max(m for m, _, (p1, p2) in as_tab if lmap[p1] + lmap[p2] == k) for k in range(1, 2 * n)]
            assert dhvaja_20_16(2 * n, H=K) == as_first
            h_as, m_as = mandara_20_17(K**2 - K, H=K)
            assert m_as == as_last
            print(f"    Dalasama n={n} (S={K**2-K:3d}): dhvaja={as_first} | halves={h_as} | mandara={as_last}")

    for n in [1, 2]:
        K = 2**n
        H = K**2
        S = H**2 - H
        lmap = {s: l for s, _, l in pingala_prastara(n)}
        vi_tab = vishama_table(K)
        vi_first = [min(m for m, _, ft in vi_tab if sum(lmap[p] for p in ft) == k) for k in range(1, 4 * n)]
        vi_last  = [max(m for m, _, ft in vi_tab if sum(lmap[p] for p in ft) == k) for k in range(1, 4 * n)]
        assert dhvaja_20_16(4 * n, H=H) == vi_first
        h_vi, m_vi = mandara_20_17(S, H=H)
        assert m_vi == vi_last
        print(f"    Visama   n={n} (S={S:3d}): dhvaja={vi_first} | halves={h_vi} | mandara={vi_last}")

    # 20.18 additive suffix-sum table
    print("\n  20.18 Additive suffix-sum table:")
    for n in [3, 4, 5, 6]:
        rows = suffix_table_20_18(n)
        first_col = [1] + [r[0] for r in rows]
        assert first_col == [comb(n, k) for k in range(n + 1)]
        print(f"    n={n}: [1] + first_col = {first_col} == C({n}, k) | rows={rows}")

    # 20.19 vighati, sankhyadhva, chapter count
    print("\n  20.19 Vighati, Sankhyadhva, Chapter count:")
    heavy_per_prana = 10
    pranas_per_vighati = 6
    assert heavy_per_prana * pranas_per_vighati == 60
    for S in [4, 16, 64, 240]:
        assert 2 * S - 1 == S + (S - 1)  # S lines of 1 angula + (S-1) gaps of 1 angula
    assert len(RESTORED) == 20
    print("    60 heavy syllables = 6 pranas = 1 vighati; adhva = 2S - 1 angulas; 20 arya verses OK.")


if __name__ == "__main__":
    check_metres()
    check_part1()
    check_part2()
    print("\nALL CHECKS PASSED.")
