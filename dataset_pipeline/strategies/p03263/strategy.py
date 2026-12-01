# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 3\n1 2 3\n0 1 1\n",
    "3 2\n1 0\n2 1\n1 0\n",
    "1 5\n9 9 9 9 9\n",
    "1 1\n0\n",
    "1 1\n7\n",
    "2 2\n1 1\n1 1\n",
    "3 3\n1 0 1\n0 1 0\n1 0 1\n",
    "4 4\n9 8 7 6\n5 4 3 2\n1 0 9 8\n7 6 5 4\n",
    "5 1\n1\n2\n3\n4\n5\n",
    "6 6\n1 1 1 1 1 1\n1 1 1 1 1 1\n1 1 1 1 1 1\n1 1 1 1 1 1\n1 1 1 1 1 1\n1 1 1 1 1 1\n",
]


@st.composite
def _grid(draw):
    H = draw(st.integers(min_value=1, max_value=10))
    W = draw(st.integers(min_value=1, max_value=10))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        cell = st.integers(min_value=0, max_value=9)
    elif mode == 1:
        cell = st.sampled_from([1, 3, 5, 7, 9, 0, 2])
    else:
        cell = st.sampled_from([0, 2, 4, 6, 8, 1])
    rows = []
    for _ in range(H):
        row = draw(st.lists(cell, min_size=W, max_size=W))
        rows.append(" ".join(map(str, row)))
    return "%d %d\n" % (H, W) + "\n".join(rows) + "\n"


@st.composite
def _thin(draw):
    if draw(st.booleans()):
        H, W = 1, draw(st.integers(min_value=1, max_value=12))
    else:
        H, W = draw(st.integers(min_value=1, max_value=12)), 1
    rows = []
    for _ in range(H):
        row = draw(st.lists(st.integers(min_value=0, max_value=9), min_size=W, max_size=W))
        rows.append(" ".join(map(str, row)))
    return "%d %d\n" % (H, W) + "\n".join(rows) + "\n"


def inputs():
    return st.one_of(_grid(), _grid(), _thin())
