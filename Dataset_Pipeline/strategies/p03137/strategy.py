# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 5\n10 12 1 2 14\n",
    "3 7\n-10 -3 0 9 -100 2 17\n",
    "100 1\n-100000\n",
    "1 1\n0\n",
    "1 2\n-100000 100000\n",
    "2 2\n-100000 100000\n",
    "1 5\n5 4 3 2 1\n",
    "3 6\n-100000 -99999 0 1 99999 100000\n",
    "100000 3\n7 -7 0\n",
]


@st.composite
def _gen(draw):
    m = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["small", "wide", "full"]))
    if mode == "small":
        lo, hi = -max(m, 50), max(m, 50)
    elif mode == "wide":
        lo, hi = -1000, 1000
    else:
        lo, hi = -100000, 100000
    xs = draw(st.lists(st.integers(min_value=lo, max_value=hi),
                       min_size=m, max_size=m, unique=True))
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=max(1, m)),
        st.integers(min_value=1, max_value=250),
        st.integers(min_value=1, max_value=100000),
    ))
    return f"{n} {m}\n" + " ".join(map(str, xs)) + "\n"


def inputs():
    return _gen()
