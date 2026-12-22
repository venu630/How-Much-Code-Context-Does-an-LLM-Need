# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 2\n1 1 2 2 5\n",
    "4 4\n1 1 2 2\n",
    "10 3\n5 1 3 2 4 1 1 2 3 4\n",
    "1 1\n1\n",
    "6 1\n1 2 3 4 5 6\n",
    "6 1\n3 3 3 3 3 3\n",
    "8 2\n1 2 2 3 3 3 4 4\n",
    "200 5\n" + " ".join(str(i % 37 + 1) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    k = draw(st.integers(1, n))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        a = draw(st.lists(st.integers(1, n), min_size=n, max_size=n))
    else:
        m = draw(st.integers(1, n))
        a = draw(st.lists(st.integers(1, m), min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
