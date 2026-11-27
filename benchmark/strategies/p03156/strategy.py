# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "7\n5 15\n1 10 16 2 7 20 12\n",
    "8\n3 8\n5 5 5 10 10 10 15 20\n",
    "3\n5 6\n5 6 10\n",
    "3\n1 2\n1 2 3\n",
    "3\n18 19\n1 1 1\n",
    "100\n1 19\n" + " ".join(str((i % 20) + 1) for i in range(100)) + "\n",
    "100\n10 11\n" + " ".join(["20"] * 100) + "\n",
    "6\n1 19\n1 1 2 19 20 20\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(3, 100))
    a = draw(st.integers(1, 18))
    b = draw(st.integers(a + 1, 19))
    special = [1, a, a + 1, b, b + 1, 20]
    val = st.one_of(st.integers(1, 20), st.sampled_from(special))
    p = draw(st.lists(val, min_size=n, max_size=n))
    return f"{n}\n{a} {b}\n" + " ".join(map(str, p)) + "\n"


def inputs():
    return _gen()
