# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 3 3\n",
    "2 2 4\n",
    "5 3 5\n",
    "2 2 2\n",
    "1000000000 1000000000 1000000000\n",
    "999999999 999999999 999999999\n",
    "3 999999999 3\n",
    "999999999 3 1000000000\n",
]

def inputs():
    small = st.integers(min_value=2, max_value=20)
    big = st.integers(min_value=2, max_value=10**9)
    odd = st.integers(min_value=1, max_value=(10**9 - 1) // 2).map(lambda x: 2 * x + 1)
    val = st.one_of(small, big, odd, st.sampled_from([2, 3, 10**9, 10**9 - 1]))

    @st.composite
    def gen(draw):
        a = draw(val)
        b = draw(val)
        c = draw(val)
        return f"{a} {b} {c}\n"

    return gen()
