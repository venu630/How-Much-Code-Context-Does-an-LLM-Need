# MASK_UNREACHABLE
from hypothesis import strategies as st


@st.composite
def _dataset(draw):
    m = draw(st.integers(1, 30))
    edges = []
    for i in range(2, m + 1):
        p = draw(st.integers(1, i - 1))
        edges.append((p, i))
    extra = draw(st.integers(0, 20))
    if m == 1 and extra == 0:
        extra = 1
    for _ in range(extra):
        a = draw(st.integers(1, m))
        b = draw(st.integers(1, m))
        edges.append((a, b))
    perm = draw(st.permutations(list(range(1, m + 1))))
    edges = draw(st.permutations(edges))
    lines = ["%d %d" % (len(edges), m)]
    wv = st.one_of(st.integers(1, 1000), st.sampled_from([1, 1000]))
    for a, b in edges:
        a2, b2 = perm[a - 1], perm[b - 1]
        if draw(st.booleans()):
            a2, b2 = b2, a2
        lines.append("%d %d %d %d" % (a2, b2, draw(wv), draw(wv)))
    k = draw(st.integers(1, 15))
    lines.append(str(k))
    for _ in range(k):
        p = draw(st.integers(1, m))
        q = draw(st.integers(1, m))
        r = draw(st.integers(0, 1))
        lines.append("%d %d %d" % (p, q, r))
    return "\n".join(lines)


@st.composite
def _all(draw):
    ds = draw(st.lists(_dataset(), min_size=1, max_size=3))
    return "\n".join(ds) + "\n0 0\n"


def inputs():
    return _all()


def _big():
    m = 100
    edges = []
    for i in range(2, m + 1):
        edges.append((i - 1, i, (i * 37) % 1000 + 1, (i * 53) % 1000 + 1))
    for i in range(1, 101):
        a = (i * 7) % m + 1
        b = (i * 13) % m + 1
        edges.append((a, b, 1000, (i * 11) % 1000 + 1))
    lines = ["%d %d" % (len(edges), m)]
    for e in edges:
        lines.append("%d %d %d %d" % e)
    lines.append("200")
    for i in range(200):
        lines.append("%d %d %d" % ((i * 3) % m + 1, (i * 17) % m + 1, i % 2))
    return "\n".join(lines) + "\n0 0\n"


EXAMPLES = [
    "6 5\n1 2 200 10\n1 4 400 15\n1 3 250 25\n2 4 100 10\n4 5 150 20\n3 5 300 20\n2\n1 5 0\n1 5 1\n0 0\n",
    "1 1\n1 1 5 7\n2\n1 1 0\n1 1 1\n0 0\n",
    "1 2\n2 1 1000 1\n3\n2 1 0\n1 2 1\n2 2 0\n0 0\n",
    "3 2\n1 2 5 9\n1 2 3 10\n2 1 7 2\n2\n1 2 0\n2 1 1\n0 0\n",
    "4 4\n1 2 1 1000\n2 3 1 1000\n3 4 1 1000\n1 4 1000 1\n2\n4 1 0\n4 1 1\n2 3\n1 2 10 10\n2 3 20 20\n1\n3 1 1\n0 0\n",
    _big(),
]
