# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 1\n5 4 2 1\n",
    "3 2\n380 19 1\n",
    "12 3\n4 56 78 901 2 345 67 890 123 45 6 789\n",
    "1 1\n1\n",
    "1 1\n1000\n",
    "100 1\n" + " ".join(str(i) for i in range(1, 101)) + "\n",
    "100 100\n" + " ".join(str(i * 10) for i in range(1, 101)) + "\n",
    "2 2\n3 1\n",
    "3 1\n1 2 9\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 100))
    m = draw(st.integers(1, n))
    a = draw(st.lists(st.integers(1, 1000), min_size=n, max_size=n, unique=True))
    return f"{n} {m}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
