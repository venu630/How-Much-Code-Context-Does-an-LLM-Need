# MASK_UNREACHABLE
import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "4\n1\n1\n1\n2\n",
    "6\n1\n3\n2\n3\n5\n2\n",
    "20\n3\n1\n4\n1\n5\n9\n2\n6\n5\n3\n5\n8\n9\n7\n9\n3\n2\n3\n8\n4\n",
    "3\n1\n1\n1\n",
    "3\n300\n300\n300\n",
    "3\n1\n1\n300\n",
    "40\n" + "300\n" * 40,
    "50\n" + "1\n" * 50,
    "5\n1\n2\n3\n4\n300\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=3, max_value=50))
    # keep n * sum moderate for the reference DP
    max_total = max(3, 600000 // (n + 1))
    max_v = max(1, min(300, max_total // n))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        hi = min(max_v, 5)
    elif mode == 1:
        hi = min(max_v, 30)
    else:
        hi = max_v
    a = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
    if mode == 3 and draw(st.booleans()):
        v = draw(st.integers(1, hi))
        a = [v] * n
    return str(n) + "\n" + "".join(f"{x}\n" for x in a)


def inputs():
    return _gen()
