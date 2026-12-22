# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n3 1 2\n",
    "7\n5 0 7 8 3 3 2\n",
    "2\n0 0\n",
    "2\n100 100\n",
    "50\n" + " ".join(["100"] * 50) + "\n",
    "50\n" + " ".join(["0"] * 50) + "\n",
    "50\n" + " ".join(str(i * 2) for i in range(50)) + "\n",
    "5\n0 100 0 100 1\n",
    "4\n1 0 0 0\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=50))
    val = st.one_of(
        st.integers(min_value=0, max_value=100),
        st.sampled_from([0, 1, 100]),
    )
    d = draw(st.lists(val, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, d))}\n"


def inputs():
    return _gen()
