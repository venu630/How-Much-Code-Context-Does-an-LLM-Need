# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "6\n1 2 3 4 5 6\n",
    "2\n10 -10\n",
    "2\n1000000000 1000000000\n",
    "2\n-1000000000 1000000000\n",
    "3\n0 0 0\n",
    "5\n-1000000000 -1000000000 -1000000000 -1000000000 -1000000000\n",
    "200\n" + " ".join(["1000000000"] * 200) + "\n",
    "200\n" + " ".join(str((-1) ** i * 1000000000) for i in range(200)) + "\n",
    "4\n7 -3 -3 7\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.sampled_from(["full", "small", "extreme"]))
    if mode == "full":
        el = st.integers(min_value=-10**9, max_value=10**9)
    elif mode == "small":
        el = st.integers(min_value=-10, max_value=10)
    else:
        el = st.sampled_from([-10**9, 10**9, 0, 1, -1])
    a = draw(st.lists(el, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
