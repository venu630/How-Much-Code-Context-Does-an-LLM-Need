# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n-2 5 -1\n",
    "2\n-1 -3\n",
    "5\n0 0 0 0 0\n",
    "2\n1000000 -1000000\n",
    "2\n-1000000 1000000\n",
    "50\n" + " ".join(str(1000000 if i % 2 == 0 else -1000000) for i in range(50)) + "\n",
    "50\n" + " ".join(str(1000000 - i * 40000) for i in range(50)) + "\n",
    "4\n3 -3 3 -3\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=50))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        elem = st.integers(min_value=-3, max_value=3)
    elif mode == 1:
        elem = st.integers(min_value=-10**6, max_value=10**6)
    else:
        elem = st.sampled_from([-10**6, 10**6, 0, 1, -1])
    a = draw(st.lists(elem, min_size=n, max_size=n))
    return "%d\n%s\n" % (n, " ".join(map(str, a)))


def inputs():
    return _gen()
