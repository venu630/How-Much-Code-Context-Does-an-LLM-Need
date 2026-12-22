# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "6 4\n-10 8 2 1 2 6\n",
    "6 4\n-6 -100 50 -2 -5 -3\n",
    "6 3\n-6 -100 50 -2 -5 -3\n",
    "1 1\n5\n",
    "1 1\n-5\n",
    "1 100\n-10000000\n",
    "50 100\n" + " ".join(str((-1) ** i * 10000000) for i in range(50)) + "\n",
    "50 1\n" + " ".join(["-10000000"] * 50) + "\n",
    "5 100\n0 0 0 0 0\n",
    "3 2\n10000000 -10000000 10000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=50))
    k = draw(st.one_of(
        st.integers(min_value=1, max_value=100),
        st.integers(min_value=1, max_value=min(100, n + 3)),
        st.sampled_from([1, 100, min(100, n), min(100, 2 * n)]),
    ))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        elem = st.integers(min_value=-10**7, max_value=10**7)
    elif mode == 1:
        elem = st.integers(min_value=-10, max_value=10)
    elif mode == 2:
        elem = st.sampled_from([-10**7, 10**7, 0, -1, 1])
    else:
        elem = st.integers(min_value=-10**7, max_value=-1)
    v = draw(st.lists(elem, min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, v)) + "\n"


def inputs():
    return _gen()
