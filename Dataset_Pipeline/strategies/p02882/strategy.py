# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 2 4\n",
    "12 21 10\n",
    "3 1 8\n",
    "1 1 1\n",
    "100 100 1000000\n",
    "100 100 1\n",
    "100 100 500000\n",
    "1 100 50\n",
    "100 1 5000\n",
    "7 3 74\n",
]


@st.composite
def _gen(draw):
    a = draw(st.one_of(st.integers(1, 100), st.sampled_from([1, 2, 100])))
    b = draw(st.one_of(st.integers(1, 100), st.sampled_from([1, 2, 100])))
    mx = a * a * b
    half = mx // 2
    cands = [1, mx, max(1, half), min(mx, half + 1), max(1, half - 1)]
    x = draw(st.one_of(st.integers(1, mx), st.sampled_from(cands)))
    return f"{a} {b} {x}\n"


def inputs():
    return _gen()
