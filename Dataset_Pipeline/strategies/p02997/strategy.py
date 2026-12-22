from hypothesis import strategies as st

EXAMPLES = [
    "5 3\n",
    "5 8\n",
    "2 0\n",
    "2 1\n",
    "3 0\n",
    "3 1\n",
    "4 0\n",
    "100 0\n",
    "100 4851\n",
    "100 4850\n",
    "50 100\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=100))
    lim = (n - 1) * (n - 2) // 2
    full = n * (n - 1) // 2
    mode = draw(st.integers(min_value=0, max_value=9))
    if mode <= 6 and lim > 0:
        # region of interest: d > 0
        k = draw(st.integers(min_value=0, max_value=lim - 1))
    elif mode == 7 and lim > 0:
        # large d, many wrap-arounds
        k = draw(st.integers(min_value=0, max_value=min(lim - 1, 5)))
    elif mode == 8:
        k = draw(st.integers(min_value=lim, max_value=full))
    else:
        k = draw(st.integers(min_value=0, max_value=full))
    return f"{n} {k}\n"


def inputs():
    return _gen()
