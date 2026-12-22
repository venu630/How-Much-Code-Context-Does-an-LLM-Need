from hypothesis import strategies as st

EXAMPLES = [
    "3 2 5\n1 2 3\n2 3 3\n2\n3 2\n1 3\n",
    "4 0 1\n1\n2 1\n",
    "5 4 4\n1 2 2\n2 3 2\n3 4 3\n4 5 2\n4\n1 5\n5 1\n2 4\n3 1\n",
    "2 1 10\n1 2 10\n2\n1 2\n2 1\n",
    "2 1 5\n1 2 6\n2\n1 2\n2 1\n",
    "4 3 9\n1 2 3\n2 3 3\n3 4 3\n3\n1 4\n4 1\n2 4\n",
    "4 6 6\n1 2 2\n1 3 3\n1 4 7\n2 3 2\n2 4 4\n3 4 6\n4\n1 4\n4 1\n2 3\n3 2\n",
    "6 5 3\n1 2 1\n2 3 2\n3 4 3\n4 5 4\n5 6 1\n5\n1 6\n6 1\n1 4\n3 5\n2 6\n",
]


@st.composite
def _graph(draw):
    n = draw(st.integers(2, 8))
    L = draw(st.integers(1, 60))
    pairs = [(a, b) for a in range(1, n + 1) for b in range(a + 1, n + 1)]
    chosen = draw(st.lists(st.sampled_from(pairs), unique=True,
                           min_size=1, max_size=len(pairs)))
    lo = max(1, (L + 2) // 3)
    edges = []
    for a, b in chosen:
        big = draw(st.integers(0, 5))
        if big == 0:
            c = draw(st.integers(L + 1, L + 50))
        else:
            c = draw(st.integers(lo, L))
        edges.append((a, b, c))
    qpairs = [(s, t) for s in range(1, n + 1) for t in range(1, n + 1) if s != t]
    qs = draw(st.lists(st.sampled_from(qpairs), unique=True,
                       min_size=1, max_size=min(len(qpairs), 20)))
    lines = [f"{n} {len(edges)} {L}"]
    lines += [f"{a} {b} {c}" for a, b, c in edges]
    lines.append(str(len(qs)))
    lines += [f"{s} {t}" for s, t in qs]
    return "\n".join(lines) + "\n"


def inputs():
    return _graph()
