# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 1\n",
    "1 2\n",
    "2 2\n",
    "1 1\n",
    "3 3\n",
    "1 3\n",
    "2 3\n",
    "3 2\n",
    "2 1\n",
]


def inputs():
    @st.composite
    def gen(draw):
        a = draw(st.integers(min_value=1, max_value=3))
        b = draw(st.integers(min_value=1, max_value=3))
        return f"{a} {b}\n"
    return gen()
