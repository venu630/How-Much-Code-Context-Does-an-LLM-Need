# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "0 0 1 2\n",
    "-2 -2 1 1\n",
    "0 0 1 1\n",
    "-1000 -1000 1000 1000\n",
    "999 999 1000 1000\n",
    "-1000 -1000 -999 -999\n",
    "-1000 500 1000 501\n",
    "5 -1000 6 1000\n",
]


@st.composite
def _gen(draw):
    sx = draw(st.integers(min_value=-1000, max_value=999))
    tx = draw(st.one_of(
        st.integers(min_value=sx + 1, max_value=min(1000, sx + 5)),
        st.integers(min_value=sx + 1, max_value=1000),
    ))
    sy = draw(st.integers(min_value=-1000, max_value=999))
    ty = draw(st.one_of(
        st.integers(min_value=sy + 1, max_value=min(1000, sy + 5)),
        st.integers(min_value=sy + 1, max_value=1000),
    ))
    return f"{sx} {sy} {tx} {ty}\n"


def inputs():
    return _gen()
