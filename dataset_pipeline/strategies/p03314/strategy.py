# MASK_UNREACHABLE
import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3 2 1\n1\n",
    "4 2 2\n1 2\n",
    "7 4 5\n1 2 3 1 2\n",
    "5 4 3\n1 1 1\n",
    "10 3 5\n1 1 2 3 3\n",
    "25000 400 4\n3 7 31 127\n",
    "1 1 1\n1\n",
    "2 2 2\n2 2\n",
    "25000 400 6\n5 9 5 1 2 3\n",
    "300 50 10\n1 2 3 4 5 6 7 8 9 1\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.sampled_from(["biased", "biased", "biased", "random", "small"]))
    if mode == "small":
        K = draw(st.integers(1, 5))
        N = draw(st.integers(1, 12))
    else:
        K = draw(st.integers(1, 400))
        N = draw(st.integers(1, 3000))
    M = draw(st.integers(1, min(N, 200)))

    if mode in ("biased", "small") and K >= 2 and N >= 2 and M >= 2:
        c = draw(st.integers(1, K - 1))
        A = draw(st.lists(st.integers(1, c), min_size=M, max_size=M))
        i = draw(st.integers(0, M - 2))
        j = draw(st.integers(i + 1, M - 1))
        A[j] = A[i]
    else:
        A = draw(st.lists(st.integers(1, K), min_size=M, max_size=M))

    return "%d %d %d\n%s\n" % (N, K, M, " ".join(map(str, A)))


def inputs():
    return _gen()
