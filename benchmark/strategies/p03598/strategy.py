# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1\n10\n2\n",
    "2\n9\n3 6\n",
    "5\n20\n11 12 9 17 12\n",
    "1\n2\n1\n",
    "3\n100\n1 99 50\n",
    "100\n100\n" + " ".join(str((i % 99) + 1) for i in range(100)) + "\n",
    "100\n2\n" + " ".join(["1"] * 100) + "\n",
    "4\n7\n3 4 1 6\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 100))
    k = draw(st.integers(2, 100))
    xs = draw(st.lists(st.integers(1, k - 1), min_size=n, max_size=n))
    return f"{n}\n{k}\n" + " ".join(map(str, xs)) + "\n"


def inputs():
    return _gen()
