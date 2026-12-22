# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1 1 2 2\n",
    "314 159 2653 589\n",
    "1 1 1 1\n",
    "5 5 5 5\n",
    "1 1 1 300000\n",
    "1 1 300000 1\n",
    "100000 100000 100000 100000\n",
    "1 1 200000 200000\n",
    "299999 1 300000 300000\n",
]


@st.composite
def _gen(draw):
    hi = draw(st.sampled_from([3, 10, 100, 1000, 100000]))
    r1 = draw(st.integers(1, hi))
    r2 = draw(st.integers(r1, hi))
    c1 = draw(st.integers(1, hi))
    c2 = draw(st.integers(c1, hi))
    return f"{r1} {c1} {r2} {c2}\n"


def inputs():
    return _gen()
