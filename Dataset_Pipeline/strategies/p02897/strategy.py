# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = [f"{n} {len(edges)}"]
    for a, b in edges:
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "1 0\n",
    "2 1\n1 2\n",
    "2 2\n1 2\n2 1\n",
    "3 3\n1 2\n2 3\n3 1\n",
    "4 5\n1 2\n2 3\n2 4\n4 1\n4 3\n",
    "4 5\n1 2\n2 3\n3 4\n4 1\n1 3\n",
    "6 9\n1 2\n2 3\n3 4\n4 5\n5 6\n6 1\n2 5\n1 4\n3 6\n",
    "5 4\n1 2\n2 3\n3 4\n4 5\n",
    "6 7\n1 2\n2 3\n3 4\n4 5\n5 6\n6 1\n1 3\n",
]


@st.composite
def _random_graph(draw):
    n = draw(st.integers(min_value=1, max_value=40))
    if n == 1:
        return _fmt(1, [])
    all_pairs = [(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if a != b]
    m = draw(st.integers(min_value=0, max_value=min(200, len(all_pairs))))
    idxs = draw(st.lists(st.integers(min_value=0, max_value=len(all_pairs) - 1),
                         min_size=m, max_size=m, unique=True))
    edges = [all_pairs[i] for i in idxs]
    return _fmt(n, edges)


@st.composite
def _cycle_graph(draw):
    n = draw(st.integers(min_value=2, max_value=40))
    k = draw(st.integers(min_value=2, max_value=n))
    perm = draw(st.permutations(list(range(1, n + 1))))
    cyc = perm[:k]
    edges = set()
    for i in range(k):
        edges.add((cyc[i], cyc[(i + 1) % k]))
    extra = draw(st.lists(
        st.tuples(st.integers(min_value=1, max_value=n), st.integers(min_value=1, max_value=n)),
        max_size=60))
    for a, b in extra:
        if a != b and len(edges) < 200:
            edges.add((a, b))
    edges = list(edges)
    order = draw(st.permutations(list(range(len(edges)))))
    edges = [edges[i] for i in order]
    return _fmt(n, edges)


def inputs():
    return st.one_of(_random_graph(), _cycle_graph())
