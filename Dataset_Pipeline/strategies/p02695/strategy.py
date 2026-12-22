import itertools
from hypothesis import strategies as st


def _fmt(n, m, quads):
    lines = ["%d %d %d" % (n, m, len(quads))]
    for a, b, c, d in quads:
        lines.append("%d %d %d %d" % (a, b, c, d))
    return "\n".join(lines) + "\n"


def _all_triples(n, m):
    return [(a, b, c) for a in range(1, n + 1) for b in range(a + 1, n + 1) for c in range(m)]


def _max_example():
    n, m = 10, 10
    trip = _all_triples(n, m)
    quads = []
    for i in range(50):
        a, b, c = trip[(i * 37) % len(trip)]
        quads.append((a, b, c, 100000 - i * 7))
    # ensure uniqueness
    seen = set()
    out = []
    for q in quads:
        if q[:3] not in seen:
            seen.add(q[:3])
            out.append(q)
    return _fmt(n, m, out)


EXAMPLES = [
    "3 4 3\n1 3 3 100\n1 2 2 10\n2 3 2 10\n",
    "4 6 10\n2 4 1 86568\n1 4 0 90629\n2 3 0 90310\n3 4 1 29211\n3 4 3 78537\n3 4 2 8580\n1 2 1 96263\n1 4 2 2156\n1 2 0 94325\n1 4 3 94328\n",
    "10 10 1\n1 10 9 1\n",
    "2 1 1\n1 2 0 100000\n",
    "2 2 2\n1 2 0 5\n1 2 1 7\n",
    "5 1 3\n1 2 0 1\n2 5 0 1\n1 5 0 100000\n",
    _max_example(),
]


@st.composite
def _gen(draw):
    size_choice = draw(st.integers(0, 9))
    if size_choice < 7:
        n = draw(st.integers(2, 6))
        m = draw(st.integers(1, 7))
    else:
        n = draw(st.integers(2, 10))
        m = draw(st.integers(1, 10))
    trip = _all_triples(n, m)
    qmax = min(50, len(trip))
    idxs = draw(st.lists(st.integers(0, len(trip) - 1), min_size=1, max_size=qmax, unique=True))
    quads = []
    for i in idxs:
        a, b, c = trip[i]
        d = draw(st.one_of(st.integers(1, 100000), st.sampled_from([1, 100000])))
        quads.append((a, b, c, d))
    return _fmt(n, m, quads)


def inputs():
    return _gen()
