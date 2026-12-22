from hypothesis import strategies as st
import itertools


def _fmt(n, edges):
    lines = [f"{n} {len(edges)}"]
    for a, b in edges:
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


def _complete(n):
    return list(itertools.combinations(range(1, n + 1), 2))


EXAMPLES = [
    "3 3\n1 2\n1 3\n2 3\n",
    "7 7\n1 3\n2 7\n3 4\n4 5\n4 6\n5 6\n6 7\n",
    "2 0\n",
    "2 1\n1 2\n",
    _fmt(8, _complete(8)),
    "8 0\n",
    _fmt(8, [(i, i + 1) for i in range(1, 8)]),
    _fmt(5, [(1, 2), (2, 3), (3, 4), (4, 5), (1, 5)]),
    _fmt(6, [(2, 3), (3, 4), (4, 5), (5, 6)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=8))
    all_edges = _complete(n)
    mode = draw(st.integers(0, 3))
    if mode == 0:
        edges = list(all_edges)
    elif mode == 1:
        edges = []
    else:
        idxs = draw(st.lists(st.integers(0, len(all_edges) - 1), unique=True,
                             max_size=len(all_edges)))
        edges = [all_edges[i] for i in idxs]
    edges = draw(st.permutations(edges)) if edges else edges
    return _fmt(n, edges)


def inputs():
    return _gen()
