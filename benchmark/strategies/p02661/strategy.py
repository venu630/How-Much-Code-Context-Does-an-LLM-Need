# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2\n1 2\n2 3\n",
    "3\n100 100\n10 10000\n1 1000000000\n",
    "2\n1 1\n1 1\n",
    "2\n1000000000 1000000000\n1 1\n",
    "3\n1 1\n1 1\n1 1\n",
    "4\n1 1000000000\n1 1000000000\n1 1000000000\n1 1000000000\n",
    "5\n1 3\n2 5\n4 4\n1 1\n7 9\n",
    "6\n5 5\n5 5\n5 5\n6 6\n6 6\n6 6\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 6), st.integers(2, 200)))
    hi = draw(st.sampled_from([3, 10, 100, 10**6, 10**9]))
    lines = [str(n)]
    for _ in range(n):
        a = draw(st.integers(1, hi))
        b = draw(st.integers(a, hi))
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
