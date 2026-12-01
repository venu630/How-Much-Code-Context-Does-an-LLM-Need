import math
import string
import itertools
from hypothesis import strategies as st

SAMPLE = """3 3
1
2
3
1 2 1
1 3 1
2 3 10
3 2
100
10000
1000000
1 2 2
1 3 3
6 6
2
3
5
7
11
13
1 3 17
3 5 19
5 1 23
2 4 29
4 6 31
6 2 37
11 16
74
25
3
39
55
18
74
55
74
3
18
1 7 200
9 1 423
2 9 205
6 2 255
2 5 123
4 2 193
2 3 200
10 2 333
2 11 256
3 10 171
4 10 512
1 2 201
8 5 314
6 7 150
11 6 257
7 9 315
0 0
"""

EXAMPLES = [
    SAMPLE,
    "2 1\n1\n1\n1 2 1\n0 0\n",
    "2 1\n1\n2\n2 1 1000000\n0 0\n",
    "3 1\n5\n5\n5\n1 2 7\n0 0\n",
    "4 3\n1\n1000000\n1000000\n1\n1 2 3\n2 3 4\n3 4 5\n0 0\n",
    "5 4\n3\n3\n3\n3\n3\n1 2 1\n2 3 1\n3 4 1\n4 5 1\n0 0\n",
    "4 4\n4\n3\n2\n1\n1 2 10\n2 3 10\n3 4 10\n4 1 1\n4 2\n1\n1\n2\n2\n1 2 5\n3 4 6\n0 0\n",
    "200 199\n" + "".join("%d\n" % (i % 7 + 1) for i in range(200))
    + "".join("%d %d %d\n" % (i, i + 1, (i * 37) % 1000 + 1) for i in range(1, 200)) + "0 0\n",
]


@st.composite
def dataset(draw):
    n = draw(st.one_of(st.integers(2, 6), st.integers(2, 30), st.integers(2, 80)))
    hmax = draw(st.sampled_from([1, 2, 3, 5, 10, 1000000]))
    h = draw(st.lists(st.integers(1, hmax), min_size=n, max_size=n))
    cmax = draw(st.sampled_from([1, 3, 10, 1000000]))
    pairs = [(a, b) for a in range(1, n + 1) for b in range(a + 1, n + 1)]
    chosen = set()
    if draw(st.booleans()):
        # spanning tree
        for v in range(2, n + 1):
            u = draw(st.integers(1, v - 1))
            chosen.add((u, v))
    limit = min(len(pairs), 150)
    extra_max = max(0, limit - len(chosen))
    k = draw(st.integers(0, min(extra_max, 60)))
    idxs = draw(st.lists(st.integers(0, len(pairs) - 1), min_size=k, max_size=k))
    for i in idxs:
        if len(chosen) >= limit:
            break
        chosen.add(pairs[i])
    if not chosen:
        chosen.add(pairs[draw(st.integers(0, len(pairs) - 1))])
    edges = sorted(chosen)
    order = draw(st.permutations(list(range(len(edges)))))
    lines = ["%d %d" % (n, len(edges))]
    lines += [str(x) for x in h]
    for i in order:
        a, b = edges[i]
        if draw(st.booleans()):
            a, b = b, a
        c = draw(st.integers(1, cmax))
        lines.append("%d %d %d" % (a, b, c))
    return "\n".join(lines) + "\n"


@st.composite
def _inputs(draw):
    ds = draw(st.lists(dataset(), min_size=1, max_size=3))
    return "".join(ds) + "0 0\n"


def inputs():
    return _inputs()
