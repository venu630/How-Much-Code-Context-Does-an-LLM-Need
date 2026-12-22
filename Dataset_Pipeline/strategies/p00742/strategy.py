import math
import string
import itertools
from hypothesis import strategies as st

SAMPLE = """3
ACM
IBM
ICPC
3
GAME
BEST
GAMER
4
A
B
C
AB
3
A
B
CD
3
ONE
TWO
THREE
3
TWO
THREE
FIVE
3
MOV
POP
DIV
9
A
B
C
D
E
F
G
H
IJ
0
"""

EXAMPLES = [
    SAMPLE,
    "3\nA\nA\nA\n0\n",
    "3\nA\nB\nC\n0\n",
    "3\nSEND\nMORE\nMONEY\n0\n",
    "12\nA\nA\nA\nA\nA\nA\nA\nA\nA\nA\nA\nBA\n0\n",
    "3\nABCDEFGH\nABCDEFGH\nIBCDEFGH\n0\n",
    "4\nAB\nCD\nEF\nGHI\n3\nX\nY\nZ\n0\n",
    "3\nAB\nBA\nCC\n0\n",
]


@st.composite
def random_dataset(draw):
    k = draw(st.integers(1, 9) if draw(st.integers(0, 9)) else st.integers(1, 10))
    pool = draw(st.permutations(list(string.ascii_uppercase)))[:k]
    n = draw(st.integers(3, 12))
    strs = []
    for _ in range(n):
        ln = draw(st.integers(1, 8))
        s = "".join(draw(st.sampled_from(pool)) for _ in range(ln))
        strs.append(s)
    return strs


@st.composite
def sum_dataset(draw):
    n = draw(st.integers(3, 12))
    maxlen = draw(st.integers(1, 7))
    nums = []
    for _ in range(n - 1):
        ln = draw(st.integers(1, maxlen))
        if ln == 1:
            v = draw(st.integers(0, 9))
        else:
            v = draw(st.integers(10 ** (ln - 1), 10 ** ln - 1))
        nums.append(v)
    total = sum(nums)
    if total >= 10 ** 8:
        nums = [v % 1000 for v in nums]
        total = sum(nums)
    letters = draw(st.permutations(list(string.ascii_uppercase)))[:10]
    allnums = nums + [total]
    used = sorted(set("".join(str(v) for v in allnums)))
    # cap distinct letters at 9 most of the time (region reachability)
    if len(used) > 9 and draw(st.integers(0, 4)) != 0:
        return draw(random_dataset())
    mp = {d: letters[int(d)] for d in used}
    return ["".join(mp[c] for c in str(v)) for v in allnums]


def distinct(strs):
    return len(set("".join(strs)))


@st.composite
def gen(draw):
    cnt = draw(st.integers(1, 4))
    out = []
    big = 0
    for _ in range(cnt):
        if draw(st.booleans()):
            ds = draw(sum_dataset())
        else:
            ds = draw(random_dataset())
        d = distinct(ds)
        if d >= 8:
            big += 1
            if big > 1:
                continue
        out.append(str(len(ds)))
        out.extend(ds)
    if not out:
        out = ["3", "A", "B", "C"]
    out.append("0")
    return "\n".join(out) + "\n"


def inputs():
    return gen()
