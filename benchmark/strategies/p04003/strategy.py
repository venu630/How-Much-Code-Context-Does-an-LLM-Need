# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "3 3\n1 2 1\n2 3 1\n3 1 2\n",
    "8 11\n1 3 1\n1 4 2\n2 3 1\n2 5 1\n3 4 3\n3 6 3\n3 7 3\n4 8 4\n5 6 1\n6 7 5\n7 8 5\n",
    "2 0\n",
    "2 1\n1 2 1000000\n",
    "2 2\n2 1 5\n1 2 5\n",
    "4 2\n1 2 1\n3 4 1\n",
    "5 4\n1 2 1\n2 3 2\n3 4 1\n4 5 2\n",
    "150 149\n" + "".join("%d %d %d\n" % (i, i + 1, (i % 2) + 1) for i in range(1, 150)),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=40))
    m = draw(st.integers(min_value=0, max_value=80))
    small = draw(st.booleans())
    if small:
        kmax = draw(st.sampled_from([1, 2, 3, 5, 10]))
        cst = st.integers(min_value=1, max_value=kmax)
    else:
        cst = st.integers(min_value=1, max_value=10**6)
    lines = ["%d %d" % (n, m)]
    for _ in range(m):
        p = draw(st.integers(min_value=1, max_value=n))
        q = draw(st.integers(min_value=1, max_value=n - 1))
        if q >= p:
            q += 1
        c = draw(cst)
        lines.append("%d %d %d" % (p, q, c))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
