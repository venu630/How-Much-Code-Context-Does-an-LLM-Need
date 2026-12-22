# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, edges):
    lines = [f"{n} {len(edges)}"] + [f"{a} {b}" for a, b in edges]
    return "\n".join(lines) + "\n"


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(3, 8),
        st.integers(3, 60),
        st.integers(3, 200000),
    ))

    def edge():
        kind = draw(st.integers(0, 3))
        if kind == 0:
            x = draw(st.integers(2, n - 1))
            return (1, x)
        if kind == 1:
            x = draw(st.integers(2, n - 1))
            return (x, n)
        a = draw(st.integers(1, n - 1))
        b = draw(st.integers(a + 1, n))
        if (a, b) == (1, n):
            return (1, 2)
        return (a, b)

    k = draw(st.integers(1, 150))
    seen = set()
    edges = []
    for _ in range(k):
        e = edge()
        if e not in seen:
            seen.add(e)
            edges.append(e)
    if not edges:
        edges = [(1, 2)]
    return _fmt(n, edges)


def inputs():
    return _gen()


EXAMPLES = [
    "3 2\n1 2\n2 3\n",
    "4 3\n1 2\n2 3\n3 4\n",
    "100000 1\n1 99999\n",
    "5 5\n1 3\n4 5\n2 3\n2 4\n1 4\n",
    "3 1\n2 3\n",
    "3 1\n1 2\n",
    "200000 2\n1 100000\n100000 200000\n",
    "6 6\n1 2\n1 3\n1 4\n2 5\n3 5\n4 5\n",
    "6 4\n1 2\n1 3\n4 6\n5 6\n",
]
