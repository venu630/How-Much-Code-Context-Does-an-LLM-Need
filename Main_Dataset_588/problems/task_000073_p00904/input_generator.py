import math
import hypothesis.strategies as st

EXAMPLES = [
    "8\n10 0\n0 2\n-3 0\n4 2\n0 -13\n-4 1\n-2 -1\n3 -1\n",
    "1\n1 1\n",
    "1\n2 0\n",
    "1\n99 100\n",
    "1\n141 0\n",
    "4\n0 3\n-1 -1\n1 -1\n0 7\n",
    "5\n-141 0\n0 -141\n100 99\n-99 -100\n70 -70\n",
    "6\n2 1\n1 2\n3 2\n5 4\n11 0\n13 0\n",
]


@st.composite
def _pair(draw, small):
    while True:
        if small:
            m = draw(st.integers(min_value=-6, max_value=6))
            n = draw(st.integers(min_value=-6, max_value=6))
        else:
            m = draw(st.integers(min_value=-141, max_value=141))
            nb = math.isqrt(19999 - m * m)
            n = draw(st.integers(min_value=-nb, max_value=nb))
        s = m * m + n * n
        if 1 < s < 20000:
            return (m, n)
        # deterministic fallback
        return draw(st.sampled_from([(2, 0), (1, 1), (0, 3), (2, 1)]))


@st.composite
def _inputs(draw):
    q = draw(st.integers(min_value=1, max_value=30))
    lines = [str(q)]
    for _ in range(q):
        small = draw(st.booleans())
        m, n = draw(_pair(small))
        lines.append(f"{m} {n}")
    return "\n".join(lines) + "\n"


def inputs():
    return _inputs()
