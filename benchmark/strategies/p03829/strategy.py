# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 2 5\n1 2 5 7\n",
    "7 1 100\n40 43 45 105 108 115 124\n",
    "7 1 2\n24 35 40 68 72 99 103\n",
    "2 1 1\n1 2\n",
    "2 1000000000 1000000000\n1 1000000000\n",
    "3 1 1000000000\n1 500000000 1000000000\n",
    "5 3 6\n1 3 5 8 10\n",
    "6 1000000000 1\n1 2 3 4 5 6\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.sampled_from(["small", "big", "mixed"]))
    if mode == "small":
        hi = draw(st.integers(min_value=n, max_value=max(n, 1000)))
    elif mode == "big":
        hi = 10**9
    else:
        hi = draw(st.integers(min_value=n, max_value=10**9))
    xs = draw(st.lists(st.integers(min_value=1, max_value=hi),
                       min_size=n, max_size=n, unique=True))
    xs.sort()
    amode = draw(st.sampled_from(["small", "big", "any"]))
    if amode == "small":
        a = draw(st.integers(min_value=1, max_value=10))
        b = draw(st.integers(min_value=1, max_value=100))
    elif amode == "big":
        a = draw(st.integers(min_value=10**8, max_value=10**9))
        b = draw(st.integers(min_value=10**8, max_value=10**9))
    else:
        a = draw(st.integers(min_value=1, max_value=10**9))
        b = draw(st.integers(min_value=1, max_value=10**9))
    return f"{n} {a} {b}\n" + " ".join(map(str, xs)) + "\n"


def inputs():
    return _gen()
