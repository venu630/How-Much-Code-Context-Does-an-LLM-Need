# MASK_UNREACHABLE
import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, fr, bl):
    lines = ["%d %d %d" % (n, len(fr), len(bl))]
    for a, b in fr:
        lines.append("%d %d" % (a, b))
    for a, b in bl:
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "4 4 1\n2 1\n1 3\n3 2\n3 4\n4 1\n",
    "5 10 0\n1 2\n1 3\n1 4\n1 5\n3 2\n2 4\n2 5\n4 3\n5 3\n4 5\n",
    "10 9 3\n10 1\n6 7\n8 2\n2 5\n8 4\n7 3\n10 9\n6 4\n5 8\n2 6\n7 5\n3 1\n",
    "2 0 0\n",
    "2 1 0\n1 2\n",
    "2 0 1\n2 1\n",
    _fmt(200, [(i, i + 1) for i in range(1, 200)], [(1, 200), (50, 150)]),
    _fmt(150, [(1, i) for i in range(2, 151)], [(i, i + 1) for i in range(2, 50)]),
    _fmt(100, [], [(i, i + 1) for i in range(1, 100)]),
    _fmt(30, [(i, i + 1) for i in range(1, 30, 2)] + [(i, i + 2) for i in range(1, 25, 3)],
         [(i, i + 3) for i in range(2, 20, 2)]),
]


@st.composite
def _random_case(draw):
    n = draw(st.one_of(st.integers(2, 8), st.integers(2, 40), st.integers(2, 200)))
    maxpairs = min(200, n * (n - 1) // 2)
    pair = st.tuples(st.integers(1, n), st.integers(1, n - 1)).map(
        lambda t: (t[0], t[1] + 1 if t[1] >= t[0] else t[1]))
    pairs = draw(st.lists(pair, min_size=0, max_size=maxpairs,
                          unique_by=lambda p: (min(p), max(p))))
    mode = draw(st.sampled_from(["mix", "friend", "block_heavy"]))
    fr, bl = [], []
    for p in pairs:
        if mode == "friend":
            is_f = draw(st.integers(0, 9)) < 9
        elif mode == "block_heavy":
            is_f = draw(st.integers(0, 9)) < 3
        else:
            is_f = draw(st.booleans())
        (fr if is_f else bl).append(p)
    return _fmt(n, fr, bl)


@st.composite
def _structured_case(draw):
    n = draw(st.integers(2, 200))
    kind = draw(st.sampled_from(["chain", "star", "clique", "isolated"]))
    perm = draw(st.permutations(list(range(1, n + 1))))
    if kind == "chain":
        fr = [(perm[i], perm[i + 1]) for i in range(n - 1)]
    elif kind == "star":
        fr = [(perm[0], perm[i]) for i in range(1, n)]
    elif kind == "clique":
        m = min(n, 19)
        fr = [(perm[i], perm[j]) for i in range(m) for j in range(i + 1, m)]
    else:
        fr = []
    used = set((min(a, b), max(a, b)) for a, b in fr)
    cand = st.tuples(st.integers(1, n), st.integers(1, n))
    raw = draw(st.lists(cand, max_size=40))
    bl = []
    for a, b in raw:
        if a == b:
            continue
        key = (min(a, b), max(a, b))
        if key in used:
            continue
        used.add(key)
        bl.append((a, b))
    return _fmt(n, fr, bl)


def inputs():
    return st.one_of(_random_case(), _structured_case())
