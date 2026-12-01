# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2 6\n",
    "3 1 3\n",
    "5 10 1\n",
    "1 1 1\n",
    "100000 1 100000\n",
    "1 1 100000\n",
    "1 100000 1\n",
    "2 5 8\n",
    "99999 100000 1\n",
]


@st.composite
def _gen(draw):
    W = draw(st.one_of(st.integers(1, 10), st.integers(1, 100000), st.sampled_from([1, 100000])))
    a = draw(st.one_of(st.integers(1, 20), st.integers(1, 100000), st.sampled_from([1, 100000])))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        b = draw(st.integers(1, 100000))
    elif mode == 1:
        # near the touching boundary
        d = draw(st.integers(-2, 2))
        sign = draw(st.booleans())
        b = a + W + d if sign else a - W - d
        b = max(1, min(100000, b))
    elif mode == 2:
        b = a
    else:
        b = draw(st.integers(1, 20))
    return f"{W} {a} {b}\n"


def inputs():
    return _gen()
