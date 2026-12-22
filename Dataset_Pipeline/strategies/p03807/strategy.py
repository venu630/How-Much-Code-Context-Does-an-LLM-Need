# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n1 2 3\n",
    "5\n1 2 3 4 5\n",
    "2\n1 1\n",
    "2\n1 2\n",
    "2\n1000000000 1000000000\n",
    "3\n1 3 5\n",
    "4\n2 4 6 8\n",
    "6\n1 3 5 7 2 4\n",
    "200\n" + " ".join(str(1000000000 - i) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.sampled_from(["any", "odd", "even", "small", "big"]))
    if mode == "odd":
        elem = st.integers(min_value=0, max_value=499999999).map(lambda x: 2 * x + 1)
    elif mode == "even":
        elem = st.integers(min_value=1, max_value=500000000).map(lambda x: 2 * x)
    elif mode == "small":
        elem = st.integers(min_value=1, max_value=4)
    elif mode == "big":
        elem = st.integers(min_value=999999990, max_value=1000000000)
    else:
        elem = st.integers(min_value=1, max_value=1000000000)
    a = draw(st.lists(elem, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
