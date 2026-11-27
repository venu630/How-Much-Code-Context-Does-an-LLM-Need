# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 2\n1 3\n2 4\n",
    "10 3\n3 6\n5 7\n6 9\n",
    "100000 1\n1 100000\n",
    "1 1\n1 1\n",
    "5 2\n1 2\n4 5\n",
    "100000 3\n50000 50000\n50000 50000\n1 100000\n",
    "3 3\n1 1\n2 2\n3 3\n",
    "7 4\n1 7\n1 7\n2 6\n3 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 1000), st.integers(1, 100000)))
    m = draw(st.integers(1, 200))
    mode = draw(st.integers(0, 2))
    lines = []
    if mode == 0:
        # gates share a common core [a,b]
        a = draw(st.integers(1, n))
        b = draw(st.integers(a, n))
        for _ in range(m):
            l = draw(st.integers(1, a))
            r = draw(st.integers(b, n))
            lines.append(f"{l} {r}")
    else:
        for _ in range(m):
            l = draw(st.integers(1, n))
            r = draw(st.integers(l, n))
            lines.append(f"{l} {r}")
    return f"{n} {m}\n" + "\n".join(lines) + "\n"


def inputs():
    return _gen()
