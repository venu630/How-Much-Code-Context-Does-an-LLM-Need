# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = ["%d %d" % (n, len(edges))]
    for a, b in edges:
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"


def _path(n):
    return _fmt(n, [(i, i + 1) for i in range(1, n)])


def _star(n):
    return _fmt(n, [(1, i) for i in range(2, n + 1)])


def _complete(n):
    return _fmt(n, [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1)])


EXAMPLES = [
    "4 5\n1 2\n3 4\n1 3\n2 3\n1 4\n",
    "6 5\n2 3\n1 2\n5 6\n3 4\n4 5\n",
    "2 1\n1 2\n",
    _path(200),
    _star(200),
    _complete(20),
    "3 3\n1 2\n2 3\n1 3\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 60))
    perm = draw(st.permutations(list(range(1, n + 1))))
    edges = set()
    for i in range(1, n):
        p = draw(st.integers(0, i - 1))
        u, v = perm[i], perm[p]
        edges.add((min(u, v), max(u, v)))
    max_extra = min(n * (n - 1) // 2 - (n - 1), 200 - (n - 1))
    if max_extra > 0:
        k = draw(st.integers(0, max_extra))
        extras = draw(st.lists(
            st.tuples(st.integers(1, n), st.integers(1, n)),
            max_size=k))
        for a, b in extras:
            if a == b:
                continue
            e = (min(a, b), max(a, b))
            edges.add(e)
    order = draw(st.permutations(sorted(edges)))
    return _fmt(n, list(order))


def inputs():
    return _gen()
