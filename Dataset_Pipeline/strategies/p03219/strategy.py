# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "81 58\n",
    "4 54\n",
    "1 2\n",
    "100 100\n",
    "1 100\n",
    "100 2\n",
    "50 50\n",
    "99 98\n",
]


def inputs():
    @st.composite
    def gen(draw):
        x = draw(st.integers(min_value=1, max_value=100))
        y = 2 * draw(st.integers(min_value=1, max_value=50))
        return f"{x} {y}\n"
    return gen()
