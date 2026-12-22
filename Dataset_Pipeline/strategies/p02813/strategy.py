# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n1 3 2\n3 1 2\n",
    "8\n7 3 5 4 2 1 6 8\n3 8 2 5 4 6 7 1\n",
    "3\n1 2 3\n1 2 3\n",
    "2\n1 2\n2 1\n",
    "2\n2 1\n2 1\n",
    "8\n1 2 3 4 5 6 7 8\n8 7 6 5 4 3 2 1\n",
    "8\n8 7 6 5 4 3 2 1\n8 7 6 5 4 3 2 1\n",
    "5\n5 4 3 2 1\n1 2 3 4 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=8))
    p = draw(st.permutations(list(range(1, n + 1))))
    if draw(st.integers(0, 3)) == 0:
        q = list(p)
    else:
        q = draw(st.permutations(list(range(1, n + 1))))
    return "%d\n%s\n%s\n" % (n, " ".join(map(str, p)), " ".join(map(str, q)))


def inputs():
    return _gen()
