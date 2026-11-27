# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n4\n0\n3\n2\n",
    "8\n2\n0\n1\n6\n0\n8\n2\n1\n",
    "1\n0\n",
    "1\n1\n",
    "1\n1000000000\n",
    "5\n1\n1\n1\n1\n1\n",
    "6\n1\n0\n1\n1\n0\n1\n",
    "3\n1000000000\n999999999\n1000000000\n",
    "10\n" + "".join("1\n" for _ in range(10)),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    val = st.one_of(
        st.integers(min_value=0, max_value=5),
        st.integers(min_value=0, max_value=10**9),
        st.sampled_from([0, 1, 10**9, 10**9 - 1]),
    )
    a = draw(st.lists(val, min_size=n, max_size=n))
    return str(n) + "\n" + "".join(str(x) + "\n" for x in a)


def inputs():
    return _gen()
