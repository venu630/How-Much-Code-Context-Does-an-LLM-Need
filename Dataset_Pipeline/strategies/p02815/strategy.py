# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1\n1000000000\n",
    "2\n5 8\n",
    "5\n52 67 72 25 79\n",
    "1\n1\n",
    "3\n1 1 1\n",
    "4\n1000000000 1000000000 1000000000 1000000000\n",
    "200\n" + " ".join(str(10**9 - i) for i in range(200)) + "\n",
    "10\n" + " ".join(str(i + 1) for i in range(10)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    val = st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=10**9),
        st.just(10**9),
    )
    cs = draw(st.lists(val, min_size=n, max_size=n))
    return f"{n}\n" + " ".join(map(str, cs)) + "\n"


def inputs():
    return _gen()
