# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n1 2 3\n",
    "4\n141421356 17320508 22360679 244949\n",
    "2\n0 0\n",
    "2\n1000000000 1000000000\n",
    "2\n0 1000000000\n",
    "5\n1 1 1 1 1\n",
    "6\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n",
    "200\n" + " ".join(str((i * 7919 + 13) % 1000000001) for i in range(200)) + "\n",
    "10\n0 0 0 0 0 0 0 0 0 7\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        elem = st.integers(min_value=0, max_value=10**9)
    elif mode == 1:
        elem = st.integers(min_value=0, max_value=10)
    elif mode == 2:
        elem = st.sampled_from([0, 1, 10**9, 10**9 - 1, 10**9 + 7 - 10**9])
    else:
        elem = st.one_of(
            st.integers(min_value=10**9 - 1000, max_value=10**9),
            st.integers(min_value=0, max_value=10**9),
        )
    arr = draw(st.lists(elem, min_size=n, max_size=n))
    return f"{n}\n" + " ".join(map(str, arr)) + "\n"


def inputs():
    return _gen()
