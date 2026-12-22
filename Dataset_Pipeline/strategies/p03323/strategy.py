# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5 4\n",
    "8 8\n",
    "11 4\n",
    "1 1\n",
    "9 7\n",
    "7 9\n",
    "15 1\n",
    "1 15\n",
    "8 1\n",
    "9 1\n",
]


def inputs():
    @st.composite
    def gen(draw):
        a = draw(st.integers(min_value=1, max_value=15))
        b = draw(st.integers(min_value=1, max_value=16 - a))
        return f"{a} {b}\n"
    return gen()
