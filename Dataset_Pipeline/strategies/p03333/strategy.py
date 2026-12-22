from hypothesis import strategies as st

EXAMPLES = [
    "3\n-5 1\n3 7\n-4 -2\n",
    "3\n1 2\n3 4\n5 6\n",
    "5\n-2 0\n-2 0\n7 8\n9 10\n-2 -1\n",
    "1\n-100000 100000\n",
    "1\n99999 100000\n",
    "1\n-100000 -99999\n",
    "4\n-100000 -99999\n99999 100000\n-100000 -99999\n99999 100000\n",
    "6\n-3 -1\n-5 -2\n-10 -9\n-7 -6\n-2 -1\n-4 -3\n",
    "5\n0 1\n0 1\n0 1\n0 1\n0 1\n",
]


@st.composite
def _seg(draw, lo, hi):
    a = draw(st.integers(lo, hi - 1))
    b = draw(st.integers(a + 1, hi))
    return (a, b)


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    mode = draw(st.sampled_from(["small", "medium", "full"]))
    if mode == "small":
        lo, hi = -10, 10
    elif mode == "medium":
        lo, hi = -1000, 1000
    else:
        lo, hi = -100000, 100000
    segs = draw(st.lists(_seg(lo, hi), min_size=n, max_size=n))
    lines = [str(n)] + ["%d %d" % s for s in segs]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
