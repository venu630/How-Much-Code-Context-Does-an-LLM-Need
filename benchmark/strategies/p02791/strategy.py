# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n4 2 5 1 3\n",
    "4\n4 3 2 1\n",
    "6\n1 2 3 4 5 6\n",
    "8\n5 7 4 2 6 8 1 3\n",
    "1\n1\n",
    "2\n2 1\n",
    "200\n" + " ".join(str(i) for i in range(200, 0, -1)) + "\n",
    "200\n" + " ".join(str(i) for i in range(1, 201)) + "\n",
]


@st.composite
def _perm(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    kind = draw(st.integers(min_value=0, max_value=3))
    if kind == 0:
        p = draw(st.permutations(list(range(1, n + 1))))
    elif kind == 1:
        p = list(range(n, 0, -1))
    elif kind == 2:
        p = list(range(1, n + 1))
    else:
        n = draw(st.integers(min_value=1, max_value=6))
        p = draw(st.permutations(list(range(1, n + 1))))
    p = list(p)
    return f"{len(p)}\n" + " ".join(map(str, p)) + "\n"


def inputs():
    return _perm()
