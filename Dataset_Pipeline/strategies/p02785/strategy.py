# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 1\n4 1 5\n",
    "8 9\n7 9 3 2 3 8 4 6\n",
    "3 0\n1000000000 1000000000 1000000000\n",
    "1 0\n1\n",
    "1 1\n1000000000\n",
    "5 5\n1 2 3 4 5\n",
    "5 4\n7 7 7 7 7\n",
    "4 200000\n1 1 1 1\n",
    "200 0\n" + " ".join(["1000000000"] * 200) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    kmode = draw(st.integers(0, 3))
    if kmode == 0:
        k = 0
    elif kmode == 1:
        k = draw(st.integers(0, n))
    elif kmode == 2:
        k = draw(st.integers(n, 200000))
    else:
        k = draw(st.integers(0, 200000))
    hi = draw(st.sampled_from([1, 10, 1000, 10**9]))
    h = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, h)) + "\n"


def inputs():
    return _gen()
