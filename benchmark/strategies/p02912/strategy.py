# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 3\n2 13 8\n",
    "4 4\n1 9 3 5\n",
    "1 1\n1\n",
    "1 1\n1000000000\n",
    "10 1\n" + " ".join(["1000000000"] * 10) + "\n",
    "5 5\n1 1 1 1 1\n",
    "200 200\n" + " ".join(str(10**9 - i) for i in range(200)) + "\n",
    "6 3\n7 7 7 2 2 1000000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        m = n
    else:
        m = draw(st.integers(min_value=1, max_value=n))
    vstyle = draw(st.integers(0, 3))
    if vstyle == 0:
        vals = st.integers(1, 10**9)
    elif vstyle == 1:
        vals = st.integers(1, 20)
    elif vstyle == 2:
        vals = st.sampled_from([1, 2, 10**9, 10**9 - 1, 2**29])
    else:
        vals = st.integers(1, 1000)
    a = draw(st.lists(vals, min_size=n, max_size=n))
    return f"{n} {m}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
