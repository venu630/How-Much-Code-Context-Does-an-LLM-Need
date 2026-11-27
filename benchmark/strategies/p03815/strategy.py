# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "7\n",
    "149696127901\n",
    "1\n",
    "6\n",
    "11\n",
    "12\n",
    "1000000000000000\n",
    "999999999999999\n",
    "22\n",
    "17\n",
]


def inputs():
    small = st.integers(min_value=1, max_value=100)
    big = st.integers(min_value=1, max_value=10**15)

    @st.composite
    def by_rem(draw):
        p = draw(st.integers(min_value=0, max_value=10**15 // 11 - 1))
        q = draw(st.integers(min_value=0, max_value=10))
        x = p * 11 + q
        if x < 1:
            x = 1
        return x

    return st.one_of(small, big, by_rem()).map(lambda x: f"{x}\n")
