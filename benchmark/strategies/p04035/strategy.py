# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 50\n30 20 10\n",
    "2 21\n10 10\n",
    "5 50\n10 20 30 40 50\n",
    "2 20\n10 10\n",
    "2 1\n1 1\n",
    "2 1000000000\n1000000000 1000000000\n",
    "4 10\n1 2 3 4\n",
    "6 10\n5 5 1 1 5 5\n",
    "200 1000000000\n" + " ".join(["1000000000"] * 200) + "\n",
    "200 7\n" + " ".join(str((i % 5) + 1) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        hi = 10
        L = draw(st.integers(min_value=1, max_value=25))
    elif mode == 1:
        hi = 100
        L = draw(st.integers(min_value=1, max_value=200))
    elif mode == 2:
        hi = 10**9
        L = draw(st.integers(min_value=1, max_value=10**9))
    else:
        hi = 1000
        L = draw(st.integers(min_value=1500, max_value=2000))
    a = draw(st.lists(st.integers(min_value=1, max_value=hi), min_size=n, max_size=n))
    return f"{n} {L}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
