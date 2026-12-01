# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 3\n1 2 3 4 5\n",
    "15 14\n50 26 27 21 41 7 42 35 7 5 5 36 39 1 45\n",
    "1 1\n1\n",
    "1 1\n50\n",
    "50 50\n" + " ".join(["50"] * 50) + "\n",
    "50 1\n" + " ".join(str(i) for i in range(1, 51)) + "\n",
    "3 2\n7 7 7\n",
    "50 25\n" + " ".join(str((i * 37) % 50 + 1) for i in range(50)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=50))
    k = draw(st.integers(min_value=1, max_value=n))
    ls = draw(st.lists(st.integers(min_value=1, max_value=50), min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, ls)) + "\n"


def inputs():
    return _gen()
