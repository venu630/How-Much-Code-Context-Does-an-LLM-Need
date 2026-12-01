# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = [f"{n} {len(edges)}"] + [f"{a} {b}" for a, b in edges]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "4 3\n1 2\n2 3\n1 4\n",
    "2 5\n1 2\n2 1\n1 2\n2 1\n1 2\n",
    "8 8\n1 2\n3 4\n1 5\n2 8\n3 7\n5 2\n4 1\n6 8\n",
    "2 2\n1 2\n2 1\n",
    _fmt(50, [(i % 50 + 1, (i + 1) % 50 + 1) for i in range(50)]),
    _fmt(50, [(1, 50)] * 50),
    _fmt(3, [(1, 2)] * 2),
    _fmt(50, [(1, i) for i in range(2, 50)] + [(50, 1), (2, 3)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 50))
    m = draw(st.integers(2, 50))
    edges = []
    for _ in range(m):
        a = draw(st.integers(1, n))
        b = draw(st.integers(1, n - 1))
        if b >= a:
            b += 1
        edges.append((a, b))
    return _fmt(n, edges)


def inputs():
    return _gen()
