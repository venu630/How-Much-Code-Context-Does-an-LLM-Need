# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n3 4 6\n",
    "5\n7 46 11 20 11\n",
    "7\n994 518 941 851 647 2 581\n",
    "2\n2 2\n",
    "2\n100000 100000\n",
    "4\n2 100000 3 99999\n",
    "200\n" + " ".join(str(100000 - i) for i in range(200)) + "\n",
    "10\n" + " ".join(["2"] * 10) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    val = st.one_of(
        st.integers(min_value=2, max_value=100000),
        st.integers(min_value=2, max_value=10),
        st.sampled_from([2, 3, 99999, 100000]),
    )
    a = draw(st.lists(val, min_size=n, max_size=n))
    return f"{n}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
