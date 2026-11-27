import math
import string
import itertools
from hypothesis import strategies as st

SAMPLE = """1 10
3 3
AAA
ABA
CCC
3
A 0
B 5
C 9
3
D 2
R 1
U 2
5
10
10
10
10
10
100 100
10 10
THISISAPEN
THISISAPEN
THISISAPEN
THISISAPEN
THISISAPEN
THISISAPEN
THISISAPEN
THISISAPEN
THISISAPEN
THISISAPEN
8
T 0
H 1
I 2
S 3
A 4
P 5
E 6
N 7
9
R 1
D 3
R 8
D 2
L 9
D 2
R 9
D 2
L 9
2
20
10
0 0
"""

EX_MIN = """1 1
1 1
A
1
A 0
0
0
0 0
"""

EX_P1 = """5 10
1 4
ABBB
2
A 0
B 4
1
R 3
1
10
0 0
"""

EX_P12 = """10 20
2 5
ABCDE
EDCBA
5
A 0
B 3
C 7
D 9
E 15
4
R 4
D 1
L 4
U 1
12
1
2
3
4
5
6
7
8
9
10
11
12
0 0
"""

EX_NO = """3 5
1 3
AZZ
2
A 0
Z 1000
1
R 2
2
1000
1000
0 0
"""

EX_EXACT = """5 5
1 2
AB
2
A 0
B 5
1
R 1
1
1
0 0
"""

EX_MULTI = """1000 1000
3 3
AAA
AAA
AAA
1
A 0
4
R 2
D 2
L 2
U 2
3
5
6
7
2 2
2 2
AB
BB
2
A 0
B 1
3
R 1
D 1
L 1
2
1
1
0 0
"""

EXAMPLES = [SAMPLE, EX_MIN, EX_P1, EX_P12, EX_NO, EX_EXACT, EX_MULTI]

DIRS = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}


@st.composite
def dataset(draw, budget_steps):
    hm = draw(st.integers(1, 1000))
    hi = draw(st.integers(1, hm))
    R = draw(st.integers(1, 15))
    C = draw(st.integers(1, 15))
    k = draw(st.integers(1, 6))
    letters = draw(st.lists(st.sampled_from(string.ascii_uppercase), min_size=k, max_size=k, unique=True))
    start = letters[0]
    grid = []
    for i in range(R):
        row = draw(st.lists(st.sampled_from(letters), min_size=C, max_size=C))
        if i == 0:
            row[0] = start
        grid.append("".join(row))
    extra = draw(st.lists(st.sampled_from(string.ascii_uppercase), max_size=3, unique=True))
    types = list(letters) + [e for e in extra if e not in letters]
    dmg_strat = st.one_of(st.integers(0, 10), st.integers(0, 100), st.integers(0, 1000))
    traps = []
    for c in types:
        dv = 0 if c == start else draw(dmg_strat)
        traps.append((c, dv))
    order = draw(st.permutations(list(range(len(traps)))))
    traps = [traps[i] for i in order]
    # path
    nmoves = draw(st.integers(0, 15))
    r, c = 0, 0
    moves = []
    total = 0
    for _ in range(nmoves):
        dch = draw(st.sampled_from("UDLR"))
        dr, dc = DIRS[dch]
        if dr == -1:
            mx = r
        elif dr == 1:
            mx = R - 1 - r
        elif dc == -1:
            mx = c
        else:
            mx = C - 1 - c
        mx = min(mx, budget_steps - total)
        if mx <= 0:
            continue
        n = draw(st.integers(1, mx))
        r += dr * n
        c += dc * n
        total += n
        moves.append((dch, n))
    P = draw(st.integers(0, 12)) if total <= 20 else draw(st.integers(0, 7))
    pots = draw(st.lists(st.one_of(st.integers(1, 20), st.integers(1, 1000)), min_size=P, max_size=P))
    lines = ["%d %d" % (hi, hm), "%d %d" % (R, C)]
    lines += grid
    lines.append(str(len(traps)))
    lines += ["%s %d" % t for t in traps]
    lines.append(str(len(moves)))
    lines += ["%s %d" % m for m in moves]
    lines.append(str(P))
    lines += [str(x) for x in pots]
    return "\n".join(lines) + "\n"


@st.composite
def _inputs(draw):
    nd = draw(st.integers(1, 3))
    out = ""
    for _ in range(nd):
        out += draw(dataset(80))
    out += "0 0\n"
    return out


def inputs():
    return _inputs()
