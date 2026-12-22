# MASK_UNREACHABLE
from hypothesis import strategies as st

DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

EXAMPLES = [
    "5 5\n",
    "2 1\n",
    "11 30\n",
    "1 1\n",
    "12 31\n",
    "2 28\n",
    "12 11\n",
    "12 12\n",
    "4 30\n",
]


def inputs():
    @st.composite
    def gen(draw):
        a = draw(st.integers(1, 12))
        b = draw(st.integers(1, DAYS[a - 1]))
        return f"{a} {b}\n"
    return gen()
