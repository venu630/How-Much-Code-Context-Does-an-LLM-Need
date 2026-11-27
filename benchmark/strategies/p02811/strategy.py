# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 900\n",
    "1 501\n",
    "4 2000\n",
    "1 1\n",
    "1 500\n",
    "100 100000\n",
    "100 50000\n",
    "100 50001\n",
    "1 100000\n",
    "100 1\n",
]


@st.composite
def _boundary(draw):
    k = draw(st.integers(min_value=1, max_value=100))
    d = draw(st.integers(min_value=-2, max_value=2))
    x = min(max(500 * k + d, 1), 100000)
    return f"{k} {x}\n"


@st.composite
def _uniform(draw):
    k = draw(st.integers(min_value=1, max_value=100))
    x = draw(st.integers(min_value=1, max_value=100000))
    return f"{k} {x}\n"


@st.composite
def _extremes(draw):
    k = draw(st.sampled_from([1, 2, 99, 100]))
    x = draw(st.sampled_from([1, 2, 499, 500, 501, 49999, 50000, 50001, 99999, 100000]))
    return f"{k} {x}\n"


def inputs():
    return st.one_of(_boundary(), _uniform(), _extremes())
