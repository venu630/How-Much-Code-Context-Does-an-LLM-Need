import math
import string
import itertools
from hypothesis import strategies as st


def _fmt_dataset(table, mask):
    p = len(table)
    s = len(table[0])
    lines = ["%d %d" % (p, s)]
    col_sums = [0] * s
    for i in range(p):
        row = []
        for k in range(s):
            col_sums[k] += table[i][k]
            row.append("?" if mask[i][k] else str(table[i][k]))
        row.append(str(sum(table[i])))
        lines.append(" ".join(row))
    lines.append(" ".join(str(c) for c in col_sums) + " " + str(sum(col_sums)))
    return "\n".join(lines) + "\n"


@st.composite
def _dataset(draw):
    p = draw(st.one_of(st.integers(1, 5), st.integers(1, 30), st.integers(1, 99)))
    max_s = max(1, min(9, 200 // p))
    s = draw(st.integers(1, max_s))
    val = st.one_of(st.integers(-1000, 1000), st.integers(-10, 10))
    table = [[draw(val) for _ in range(s)] for _ in range(p)]
    mode = draw(st.sampled_from(["few", "random", "dense", "block"]))
    mask = [[False] * s for _ in range(p)]
    if mode == "few":
        n = draw(st.integers(1, min(p * s, 4)))
        for _ in range(n):
            i = draw(st.integers(0, p - 1))
            k = draw(st.integers(0, s - 1))
            mask[i][k] = True
    elif mode == "block" and p >= 2 and s >= 2:
        i1, i2 = draw(st.lists(st.integers(0, p - 1), min_size=2, max_size=2, unique=True))
        k1, k2 = draw(st.lists(st.integers(0, s - 1), min_size=2, max_size=2, unique=True))
        for i in (i1, i2):
            for k in (k1, k2):
                mask[i][k] = True
    else:
        prob = 0.7 if mode == "dense" else draw(st.sampled_from([0.1, 0.2, 0.3, 0.5]))
        thr = int(prob * 100)
        for i in range(p):
            for k in range(s):
                mask[i][k] = draw(st.integers(0, 99)) < thr
    if not any(any(r) for r in mask):
        i = draw(st.integers(0, p - 1))
        k = draw(st.integers(0, s - 1))
        mask[i][k] = True
    return _fmt_dataset(table, mask)


@st.composite
def _input(draw):
    n = draw(st.integers(1, 3))
    parts = [draw(_dataset()) for _ in range(n)]
    return "".join(d + "\n" for d in parts) + "0\n"


def inputs():
    return _input()


EXAMPLES = [
    "3 3\n? ? 70 105\n? 50 ? 150\n30 60 90 180\n45 150 240 435\n\n2 2\n? ? 40\n? ? 40\n40 40 80\n\n2 3\n? 30 40 90\n50 60 70 180\n70 90 110 270\n\n0\n",
    "1 1\n? 5\n5 5\n\n0\n",
    "2 2\n? ? 40\n? ? 40\n40 40 80\n\n0\n",
    "1 9\n1 2 3 ? 5 6 7 8 9 45\n1 2 3 4 5 6 7 8 9 45\n\n0\n",
    "2 2\n? 1000 0\n-1000 ? 0\n0 0 0\n\n0\n",
    "3 3\n? ? ? -3000\n? ? ? 3000\n1000 1000 1000 3000\n1000 1000 1000 3000\n\n0\n",
    "".join(["99 1\n"] + ["? 1000\n"] + ["1000 1000\n"] * 98 + ["99000 99000\n", "\n", "0\n"]),
    "2 3\n? ? ? 0\n? ? ? 0\n0 0 0 0\n\n1 2\n? -1000 -2000\n-1000 -1000 -2000\n\n0\n",
]
