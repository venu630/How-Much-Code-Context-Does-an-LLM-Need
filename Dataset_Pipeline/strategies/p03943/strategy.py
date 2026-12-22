# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "10 30 20\n",
    "30 30 100\n",
    "56 25 31\n",
    "1 1 1\n",
    "1 1 2\n",
    "100 100 100\n",
    "50 50 100\n",
    "100 99 1\n",
    "2 1 1\n",
]


@st.composite
def _yes(draw):
    x = draw(st.integers(1, 99))
    y = draw(st.integers(1, 100 - x))
    vals = [x, y, x + y]
    perm = draw(st.permutations(vals))
    return perm


def inputs():
    rnd = st.lists(st.integers(1, 100), min_size=3, max_size=3)
    return st.one_of(_yes(), rnd).map(lambda v: " ".join(map(str, v)) + "\n")
