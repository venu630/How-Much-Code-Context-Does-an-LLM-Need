from hypothesis import strategies as st

SAMPLE = """3 3 3 2
1 2 3 1 1
1 3 8 1 1
2 3 3 2 2
1 3
0
3 3 2 2
1 2 3 1 1
1 3 8 1 1
2 3 3 2 2
1 3
0
6 4 3 2
1 2 3 1 1
1 3 8 1 1
4 6 3 2 2
5 6 7 2 2
1 6
0
3 3 3 2
1 2 3 1 1
1 3 8 1 1
2 3 3 2 2
1 3
2
2 6 1 2
1 2 2
3 3 2 2
1 2 3 1 1
1 3 8 1 1
2 3 3 2 2
1 3
2
2 6 1 2
1 2 2
3 2 2 2
1 2 3 1 1
2 3 3 2 2
1 3
2
2 6 1 2
1 2 2
5 4 20 4
2 4 100 5 1
1 4 100 5 3
1 5 100 5 4
3 5 100 5 2
3 2
3
2 80 1 2
2 60 1 3
2 40 2 3
0 0 0 0
"""


def _fmt_dataset(n, h, k, edges, s, t, passes):
    lines = ["%d %d %d %d" % (n, len(edges), h, k)]
    for (a, b, c, hh, r) in edges:
        lines.append("%d %d %d %d %d" % (a, b, c, hh, r))
    lines.append("%d %d" % (s, t))
    lines.append(str(len(passes)))
    for mask, d in passes:
        comps = [i + 1 for i in range(k) if mask >> i & 1]
        lines.append(" ".join(map(str, [len(comps), d] + comps)))
    return "\n".join(lines)


def _big_example():
    # chain-ish graph with K=8 and all 255 passports, small N
    n, h, k = 8, 24, 8
    edges = []
    for i in range(1, n):
        edges.append((i, i + 1, 1000 * i, 3, i))
    edges.append((1, n, 10000, 24, 8))
    edges.append((2, 5, 50, 2, 3))
    passes = [(m, (m * 37) % 10000 + 1) for m in range(1, 256)]
    return _fmt_dataset(n, h, k, edges, 1, n, passes) + "\n0 0 0 0\n"


def _dense_example():
    n, h, k = 20, 24, 5
    edges = []
    cnt = 0
    for a in range(1, n + 1):
        for b in range(a + 1, n + 1):
            if (a * 7 + b * 3) % 4 == 0:
                cnt += 1
                edges.append((a, b, (a * b * 13) % 10000 + 1, (a + b) % h + 1, (a + b) % k + 1))
    passes = [(1, 5), (3, 100), (6, 30), (31, 9999), (16, 1)]
    return _fmt_dataset(n, h, k, edges, 1, n, passes) + "\n0 0 0 0\n"


EXAMPLES = [
    SAMPLE,
    "2 1 1 1\n1 2 1 1 1\n1 2\n0\n0 0 0 0\n",
    "2 1 1 1\n1 2 10000 1 1\n2 1\n1\n1 10000 1\n0 0 0 0\n",
    "3 1 5 2\n1 2 5 1 1\n1 3\n1\n2 3 1 2\n0 0 0 0\n",
    "3 2 3 1\n1 2 5 2 1\n2 3 5 2 1\n1 3\n1\n1 1 1\n0 0 0 0\n",
    _big_example(),
    _dense_example(),
    "4 4 24 3\n1 2 7 24 1\n2 3 7 1 2\n3 4 7 1 3\n1 4 30 24 2\n1 4\n3\n1 3 1\n1 4 2\n2 5 1 2\n0 0 0 0\n",
]


@st.composite
def _dataset(draw):
    n = draw(st.integers(2, 25))
    k = draw(st.integers(1, 8))
    h = draw(st.integers(1, 24))
    maxm = min(n * (n - 1) // 2, 60)
    m = draw(st.integers(1, maxm))
    pairs = draw(st.lists(
        st.tuples(st.integers(1, n), st.integers(1, n)).filter(lambda p: p[0] != p[1]).map(
            lambda p: (min(p), max(p))),
        min_size=1, max_size=m, unique=True))
    small_cost = draw(st.booleans())
    edges = []
    for (a, b) in pairs:
        c = draw(st.integers(1, 20) if small_cost else st.integers(1, 10000))
        hh = draw(st.integers(1, min(h, draw(st.sampled_from([1, 3, h])))))
        r = draw(st.integers(1, k))
        edges.append((a, b, c, hh, r))
    s = draw(st.integers(1, n))
    t = draw(st.integers(1, n).filter(lambda x: x != s))
    maxp = min((1 << k) - 1, 12)
    masks = draw(st.lists(st.integers(1, (1 << k) - 1), max_size=maxp, unique=True))
    passes = []
    for mk in masks:
        d = draw(st.integers(1, 30) if small_cost else st.integers(1, 10000))
        passes.append((mk, d))
    return _fmt_dataset(n, h, k, edges, s, t, passes)


@st.composite
def _input(draw):
    ds = draw(st.lists(_dataset(), min_size=1, max_size=3))
    return "\n".join(ds) + "\n0 0 0 0\n"


def inputs():
    return _input()
