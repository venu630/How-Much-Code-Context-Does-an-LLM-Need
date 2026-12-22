# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXA = 2020202020

EXAMPLES = [
    "3\n2 4 3\n",
    "12\n100 104 102 105 103 103 101 105 104 102 104 101\n",
    "2\n1 1\n",
    "2\n1 2020202020\n",
    "2\n2020202020 1\n",
    "5\n2020202020 2020202020 2020202020 2020202020 2020202020\n",
    "4\n1 1 1 1\n",
    "6\n1 2 3 4 5 6\n",
    "3\n1 2020202020 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        elem = st.integers(min_value=1, max_value=10)
    elif mode == 1:
        elem = st.integers(min_value=1, max_value=MAXA)
    elif mode == 2:
        elem = st.sampled_from([1, 2, MAXA - 1, MAXA])
    else:
        elem = st.integers(min_value=1, max_value=1000)
    a = draw(st.lists(elem, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
