# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 1 4\n",
    "5 2 9\n",
    "8 8 1\n",
    "0 0 0\n",
    "0 0 1\n",
    "1000000000 1000000000 1000000000\n",
    "0 0 1000000000\n",
    "1000000000 0 1000000001\n".replace("1000000001", "1000000000"),
    "2 3 6\n",
]


@st.composite
def _gen(draw):
    val = st.one_of(
        st.integers(0, 10),
        st.integers(0, 10**9),
        st.sampled_from([0, 1, 10**9, 10**9 - 1]),
    )
    a = draw(val)
    b = draw(val)
    mode = draw(st.integers(0, 2))
    if mode == 0:
        c = draw(val)
    else:
        # near the boundary A+B vs C+1
        c = a + b + draw(st.integers(-2, 2))
        c = max(0, min(10**9, c))
    return f"{a} {b} {c}\n"


def inputs():
    return _gen()
