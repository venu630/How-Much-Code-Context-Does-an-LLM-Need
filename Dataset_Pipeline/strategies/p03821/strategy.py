# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n3 5\n2 7\n9 4\n",
    "7\n3 1\n4 1\n5 9\n2 6\n5 3\n5 8\n9 7\n",
    "1\n0 1\n",
    "1\n1000000000 1000000000\n",
    "1\n0 1000000000\n",
    "2\n1 1000000000\n1 1000000000\n",
    "5\n999999999 1000000000\n999999999 1000000000\n999999999 1000000000\n999999999 1000000000\n999999999 1000000000\n",
    "4\n5 5\n10 5\n0 3\n7 7\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    small = draw(st.booleans())
    if small:
        a_st = st.integers(min_value=0, max_value=20)
        b_st = st.integers(min_value=1, max_value=20)
    else:
        a_st = st.one_of(
            st.integers(min_value=0, max_value=10**9),
            st.sampled_from([0, 1, 10**9, 10**9 - 1]),
        )
        b_st = st.one_of(
            st.integers(min_value=1, max_value=10**9),
            st.sampled_from([1, 2, 10**9, 10**9 - 1]),
        )
    lines = [str(n)]
    for _ in range(n):
        a = draw(a_st)
        b = draw(b_st)
        lines.append(f"{a} {b}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
