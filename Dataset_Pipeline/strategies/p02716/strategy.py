# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "6\n1 2 3 4 5 6\n",
    "5\n-1000 -100 -10 0 10\n",
    "10\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n",
    "27\n18 -28 18 28 -45 90 -45 23 -53 60 28 -74 -71 35 -26 -62 49 -77 57 24 -70 -93 69 -99 59 57 -49\n",
    "2\n-1000000000 -1000000000\n",
    "3\n-5 7 -5\n",
    "4\n1 -1000000000 -1000000000 1\n",
    "7\n-1000000000 -1000000000 -1000000000 -1000000000 -1000000000 -1000000000 -1000000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 8), st.integers(2, 200)))
    mode = draw(st.sampled_from(["small", "big", "mixed", "const"]))
    if mode == "small":
        el = st.integers(-10, 10)
    elif mode == "big":
        el = st.integers(-10**9, 10**9)
    elif mode == "const":
        v = draw(st.sampled_from([10**9, -10**9, 0, 1, -1]))
        el = st.just(v)
    else:
        el = st.one_of(st.integers(-10**9, 10**9), st.sampled_from([10**9, -10**9, 0]))
    a = draw(st.lists(el, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
