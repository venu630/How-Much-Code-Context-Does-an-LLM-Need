from hypothesis import strategies as st

EXAMPLES = [
    "2 2\n",
    "5 15\n",
    "2 0\n",
    "2 6\n",
    "2500 0\n",
    "2500 30\n",
    "50 75\n",
    "60 180\n",
    "3 1\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 2))
    if mode == 0:
        k = draw(st.integers(2, 60))
        s = draw(st.integers(0, 3 * k))
    elif mode == 1:
        k = draw(st.integers(2, 2500))
        s = draw(st.integers(0, min(40, 3 * k)))
    else:
        k = draw(st.integers(2, 60))
        s = draw(st.sampled_from([0, 1, k, 2 * k, 3 * k - 1, 3 * k]))
    return f"{k} {s}\n"


def inputs():
    return _gen()
