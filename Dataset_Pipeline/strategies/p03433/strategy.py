# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2018\n218\n",
    "2763\n0\n",
    "37\n514\n",
    "1\n0\n",
    "1\n1\n",
    "10000\n0\n",
    "499\n498\n",
    "499\n499\n",
    "9999\n1000\n",
    "500\n0\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=10000))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        a = draw(st.integers(min_value=0, max_value=1000))
    elif mode == 1:
        r = n % 500
        a = min(1000, max(0, r + draw(st.integers(min_value=-1, max_value=1))))
    elif mode == 2:
        n = 500 * draw(st.integers(min_value=1, max_value=20))
        a = draw(st.integers(min_value=0, max_value=1000))
    else:
        a = draw(st.sampled_from([0, 1, 499, 500, 1000]))
    return f"{n}\n{a}\n"


def inputs():
    return _gen()
