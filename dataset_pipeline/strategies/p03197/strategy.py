# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2\n1\n2\n",
    "3\n100000\n30000\n20000\n",
    "1\n1\n",
    "1\n1000000000\n",
    "4\n2\n4\n6\n8\n",
    "4\n1\n2\n3\n4\n",
    "200\n" + "".join(("1000000000\n" if i % 3 else "999999999\n") for i in range(200)),
    "5\n1000000000\n999999999\n1\n2\n1000000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    val = st.one_of(
        st.integers(min_value=1, max_value=10),
        st.sampled_from([1, 2, 999999999, 1000000000]),
        st.integers(min_value=1, max_value=10**9),
    )
    a = draw(st.lists(val, min_size=n, max_size=n))
    return str(n) + "\n" + "".join(f"{x}\n" for x in a)


def inputs():
    return _gen()
