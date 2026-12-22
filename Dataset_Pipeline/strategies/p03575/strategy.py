# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = [f"{n} {len(edges)}"]
    for a, b in edges:
        if a > b:
            a, b = b, a
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "7 7\n1 3\n2 7\n3 4\n4 5\n4 6\n5 6\n6 7\n",
    "3 3\n1 2\n1 3\n2 3\n",
    "6 5\n1 2\n2 3\n3 4\n4 5\n5 6\n",
    "2 1\n1 2\n",
    _fmt(10, [(i, j) for i in range(1, 11) for j in range(i + 1, 11)]),
    _fmt(50, [(i, i + 1) for i in range(1, 50)]),
    _fmt(50, [(i, i + 1) for i in range(1, 50)] + [(1, 50)]),
    _fmt(50, [(1, i) for i in range(2, 51)]),
    _fmt(4, [(1, 2), (2, 3), (3, 4), (1, 3)]),
]


@st.composite
def _graph(draw):
    n = draw(st.integers(min_value=2, max_value=50))
    perm = draw(st.permutations(list(range(1, n + 1))))
    tree = set()
    for i in range(2, n + 1):
        p = draw(st.integers(min_value=1, max_value=i - 1))
        a, b = perm[i - 1], perm[p - 1]
        tree.add((min(a, b), max(a, b)))
    others = [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1)
              if (i, j) not in tree]
    max_extra = min(n * (n - 1) // 2, 50) - (n - 1)
    extra = []
    if max_extra > 0 and others:
        idxs = draw(st.lists(st.integers(min_value=0, max_value=len(others) - 1),
                             unique=True, max_size=max_extra))
        extra = [others[k] for k in idxs]
    edges = list(tree) + extra
    edges = draw(st.permutations(edges))
    return _fmt(n, list(edges))


def inputs():
    return _graph()
