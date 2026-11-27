# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**15

EXAMPLES = [
    "5\n3\n2\n4\n3\n5\n",
    "10\n123\n123\n123\n123\n123\n",
    "10000000007\n2\n3\n5\n7\n11\n",
    "1\n1\n1\n1\n1\n1\n",
    "1000000000000000\n1\n1000000000000000\n1000000000000000\n1000000000000000\n1000000000000000\n",
    "1000000000000000\n1000000000000000\n1000000000000000\n1000000000000000\n1000000000000000\n1000000000000000\n",
    "6\n3\n3\n3\n3\n3\n",
    "7\n8\n9\n10\n11\n12\n",
    "1000000000000000\n999999999999999\n2\n500000000000000\n7\n3\n",
]


def _val():
    return st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=1000),
        st.integers(min_value=1, max_value=MAXV),
        st.sampled_from([1, 2, MAXV, MAXV - 1, 10**9, 10**12]),
    )


@st.composite
def _gen(draw):
    n = draw(_val())
    mode = draw(st.integers(min_value=0, max_value=3))
    vals = [draw(_val()) for _ in range(5)]
    if mode == 1:
        # make min divide n
        d = draw(st.integers(min_value=1, max_value=min(n, 1000)))
        if n % d == 0:
            idx = draw(st.integers(min_value=0, max_value=4))
            vals = [max(v, d) for v in vals]
            vals[idx] = d
    elif mode == 2:
        # all capacities > n
        if n < MAXV:
            vals = [draw(st.integers(min_value=n + 1, max_value=MAXV)) for _ in range(5)]
    return "\n".join(str(x) for x in [n] + vals) + "\n"


def inputs():
    return _gen()
