# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = [f"{n} {len(edges)}"]
    for a, b in edges:
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


def _all_pairs(n):
    return [(a, b) for a in range(1, n) for b in range(a + 1, n + 1)]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(2, 200)))
    pairs = _all_pairs(n)
    total = len(pairs)
    maxm = min(200, total)
    idxs = draw(st.lists(st.integers(0, total - 1), min_size=1, max_size=maxm, unique=True))
    edges = [pairs[i] for i in idxs]
    return _fmt(n, edges)


def inputs():
    return _gen()


EXAMPLES = [
    "3 1\n1 2\n",
    "2 1\n1 2\n",
    _fmt(200, [(i, i + 1) for i in range(1, 200)]),
    _fmt(200, [(1, 200)]),
    _fmt(10, [(1, i) for i in range(2, 11)]),
    _fmt(5, [(1, 2), (3, 4)]),
    _fmt(4, [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]),
    _fmt(100, [(2 * i - 1, 2 * i) for i in range(1, 51)]),
]
