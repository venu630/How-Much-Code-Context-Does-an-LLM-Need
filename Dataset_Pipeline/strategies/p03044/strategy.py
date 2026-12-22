# MASK_UNREACHABLE
import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3\n1 2 2\n2 3 1\n",
    "5\n2 5 2\n2 3 10\n1 3 8\n3 4 2\n",
    "2\n1 2 1\n",
    "2\n1 2 1000000000\n",
    "4\n1 2 999999999\n2 3 999999999\n3 4 999999999\n",
    "6\n1 2 2\n1 3 4\n1 4 6\n1 5 8\n1 6 10\n",
    "200\n" + "".join("%d %d %d\n" % (i - 1, i, (i % 3) + 1) for i in range(2, 201)),
    "200\n" + "".join("1 %d %d\n" % (i, 10 ** 9 - (i % 2)) for i in range(2, 201)),
]


@st.composite
def _tree(draw):
    n = draw(st.one_of(st.integers(2, 6), st.integers(2, 200)))
    shape = draw(st.sampled_from(["random", "path", "star", "recent"]))
    edges = []
    for i in range(2, n + 1):
        if shape == "path":
            p = i - 1
        elif shape == "star":
            p = 1
        elif shape == "recent":
            p = draw(st.integers(max(1, i - 3), i - 1))
        else:
            p = draw(st.integers(1, i - 1))
        w = draw(st.one_of(st.integers(1, 10),
                           st.integers(1, 10 ** 9),
                           st.sampled_from([10 ** 9, 10 ** 9 - 1])))
        edges.append((p, i, w))
    edges = draw(st.permutations(edges))
    lines = [str(n)] + ["%d %d %d" % e for e in edges]
    return "\n".join(lines) + "\n"


def inputs():
    return _tree()
