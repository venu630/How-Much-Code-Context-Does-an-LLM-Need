# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 3\n-10 10 -10 10 -10\n",
    "4 2\n10 -10 -10 10\n",
    "1 1\n-10\n",
    "10 5\n5 -4 -5 -8 -4 7 2 -4 0 7\n",
    "1 1\n1000000000\n",
    "3 3\n-1000000000 1000000000 -1000000000\n",
    "6 1\n-1 -2 -3 -4 -5 -6\n",
    "200 7\n" + " ".join(str((i * 7919 % 2000000001) - 1000000000) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    k = draw(st.integers(1, n))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        el = st.integers(-10, 10)
    elif mode == 1:
        el = st.integers(-10**9, 10**9)
    else:
        el = st.sampled_from([-10**9, 10**9, 0, -1, 1])
    a = draw(st.lists(el, min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
