# MASK_UNREACHABLE
import hypothesis.strategies as st

LIMIT = 2**31 - 1


def _max_n(k):
    if k == 2:
        return 1000
    n = 1
    val = k
    while n < 1000 and val * (k - 1) <= LIMIT:
        val *= (k - 1)
        n += 1
    return n


EXAMPLES = [
    "2 2\n",
    "1 10\n",
    "1 2\n",
    "1000 2\n",
    "1 1000\n",
    "3 1000\n",
    "31 3\n",
    "2 46341\n".replace("46341", "1000"),
    "16 4\n",
    "5 100\n",
]


@st.composite
def _gen(draw):
    k = draw(st.one_of(
        st.integers(min_value=2, max_value=1000),
        st.integers(min_value=2, max_value=10),
        st.sampled_from([2, 3, 1000, 999]),
    ))
    mx = _max_n(k)
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=mx),
        st.sampled_from([1, mx]),
    ))
    return f"{n} {k}\n"


def inputs():
    return _gen()
