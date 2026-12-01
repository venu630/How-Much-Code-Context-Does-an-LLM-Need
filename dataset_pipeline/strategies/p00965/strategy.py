# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4\n1 3\n1 3\n3 6\n3 6\n",
    "4\n1 2\n2 3\n1 3\n3 4\n",
    "10\n84 302\n275 327\n364 538\n26 364\n29 386\n545 955\n715 965\n404 415\n903 942\n150 402\n",
    "1\n1 2\n",
    "1\n1 100000\n",
    "3\n99999 100000\n1 100000\n1 2\n",
    "5\n1 2\n1 2\n1 2\n1 2\n1 2\n",
    "6\n1 10\n2 3\n4 5\n6 7\n8 9\n10 11\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    maxs = draw(st.sampled_from([2, 3, 5, 10, 50, 1000, 100000]))
    lines = []
    for _ in range(n):
        a = draw(st.integers(min_value=1, max_value=maxs - 1))
        b = draw(st.integers(min_value=a + 1, max_value=maxs))
        lines.append(f"{a} {b}")
    return f"{n}\n" + "\n".join(lines) + "\n"


def inputs():
    return _gen()
