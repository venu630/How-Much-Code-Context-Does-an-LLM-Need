import itertools
from hypothesis import strategies as st


def _fmt(n, l, edges, queries):
    lines = [f"{n} {len(edges)} {l}"]
    for a, b, c in edges:
        lines.append(f"{a} {b} {c}")
    lines.append(str(len(queries)))
    for s, t in queries:
        lines.append(f"{s} {t}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    # Sample 1
    "3 2 5\n1 2 3\n2 3 3\n2\n3 2\n1 3\n",
    # Sample 2: no roads at all
    "4 0 1\n1\n2 1\n",
    # Sample 3
    "5 4 4\n1 2 2\n2 3 2\n3 4 3\n4 5 2\n20\n2 1\n3 1\n4 1\n5 1\n1 2\n3 2\n4 2\n5 2\n1 3\n2 3\n4 3\n5 3\n1 4\n2 4\n3 4\n5 4\n1 5\n2 5\n3 5\n4 5\n",
    # Smallest graph: the single road is longer than the tank, so unreachable
    "2 1 1\n1 2 2\n2\n1 2\n2 1\n",
    # Edge length equal to L, using the maximum values
    "2 1 1000000000\n2 1 1000000000\n1\n2 1\n",
    # Complete graph on 4 vertices
    _fmt(4, 3,
         [(1, 2, 1), (1, 3, 3), (1, 4, 4), (2, 3, 2), (2, 4, 1), (3, 4, 1)],
         [(s, t) for s in range(1, 5) for t in range(1, 5) if s != t]),
    # Long chain where every hop requires refueling
    _fmt(30, 7,
         [(i, i + 1, 7) for i in range(1, 30)],
         [(1, 30), (30, 1), (15, 2), (2, 15)]),
    # Disconnected components
    _fmt(6, 10,
         [(1, 2, 5), (2, 3, 6), (4, 5, 1), (5, 6, 10)],
         [(1, 3), (1, 4), (4, 6), (6, 4), (3, 1)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=30))
    pairs = list(itertools.combinations(range(1, n + 1), 2))

    # Strongly prefer at least one road so the edge-reading loop runs.
    min_m = 0 if draw(st.integers(0, 9)) == 0 else 1
    max_m = min(len(pairs), 150)
    idxs = draw(st.lists(st.integers(0, len(pairs) - 1),
                         min_size=min_m, max_size=max_m, unique=True))

    mode = draw(st.sampled_from(["small", "large", "mixed"]))
    if mode == "small":
        l = draw(st.integers(1, 10))
        cst = st.integers(1, 12)
    elif mode == "large":
        l = draw(st.integers(1, 10**9))
        cst = st.integers(1, 10**9)
    else:
        l = draw(st.integers(1, 1000))
        cst = st.one_of(st.integers(1, 1000), st.integers(1, 10**9))

    edges = []
    for k in idxs:
        a, b = pairs[k]
        if draw(st.booleans()):
            a, b = b, a
        c = draw(cst)
        edges.append((a, b, c))

    opairs = [(s, t) for s in range(1, n + 1) for t in range(1, n + 1) if s != t]
    qidx = draw(st.lists(st.integers(0, len(opairs) - 1),
                         min_size=1, max_size=min(len(opairs), 100), unique=True))
    queries = [opairs[k] for k in qidx]
    return _fmt(n, l, edges, queries)


def inputs():
    return _gen()
