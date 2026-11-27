# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n2 10 8 40\n",
    "4\n5 13 8 1000000000\n",
    "3\n1000000000 1000000000 1000000000\n",
    "2\n1 1\n",
    "2\n1 1000000000\n",
    "2\n999999937 1000000000\n",
    "5\n6 12 18 24 30\n",
    "6\n7 7 14 21 1000000000 49\n",
    "200\n" + " ".join(str(1000000000 - i * 5) for i in range(200)) + "\n",
    "10\n" + " ".join(["536870912"] * 10) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        # Fully random values.
        a = draw(st.lists(st.integers(min_value=1, max_value=10**9),
                          min_size=n, max_size=n))
    elif mode == 1:
        # Values sharing a common factor g.
        g = draw(st.integers(min_value=1, max_value=10**6))
        mx = 10**9 // g
        a = [g * draw(st.integers(min_value=1, max_value=mx)) for _ in range(n)]
    elif mode == 2:
        # Small values (many repeats likely).
        a = draw(st.lists(st.integers(min_value=1, max_value=20),
                          min_size=n, max_size=n))
    else:
        # All values equal.
        v = draw(st.integers(min_value=1, max_value=10**9))
        a = [v] * n
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
