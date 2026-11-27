# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 2\n",
    "1 7\n",
    "314 1592\n",
    "1 1\n",
    "1000000000 1000000000\n",
    "1 1000000000\n",
    "2 1000000000\n",
    "3 3\n",
    "1 2\n",
]


def inputs():
    small = st.integers(min_value=1, max_value=5)
    big = st.integers(min_value=1, max_value=10**9)
    val = st.one_of(small, big, st.sampled_from([1, 2, 3, 10**9, 10**9 - 1]))

    @st.composite
    def gen(draw):
        n = draw(val)
        m = draw(val)
        return f"{n} {m}\n"

    return gen()
