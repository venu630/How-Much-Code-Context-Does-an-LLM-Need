# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "6 3\n",
    "6 4\n",
    "1 1\n",
    "9 9\n",
    "1 8\n",
    "1 9\n",
    "5 5\n",
    "8 1\n",
    "2 9\n",
]


def inputs():
    @st.composite
    def gen(draw):
        a = draw(st.integers(min_value=1, max_value=9))
        b = draw(st.integers(min_value=1, max_value=9))
        return f"{a} {b}\n"
    return gen()
