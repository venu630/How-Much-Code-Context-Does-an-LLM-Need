# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1 3\n",
    "7 4\n",
    "5 5\n",
    "1 1\n",
    "100 100\n",
    "1 100\n",
    "100 1\n",
    "99 100\n",
    "2 1\n",
]


def inputs():
    val = st.one_of(st.integers(min_value=1, max_value=100), st.sampled_from([1, 2, 99, 100]))

    @st.composite
    def gen(draw):
        a = draw(val)
        b = draw(val)
        return f"{a} {b}\n"

    return gen()
