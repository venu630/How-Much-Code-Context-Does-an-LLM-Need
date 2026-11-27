# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 4\n",
    "1 21\n",
    "1 1\n",
    "10000 10000\n",
    "9999 9999\n",
    "1 10000\n",
    "2 2\n",
    "9999 1\n",
]


def inputs():
    val = st.one_of(
        st.integers(min_value=1, max_value=10000),
        st.sampled_from([1, 2, 3, 9999, 10000]),
    )

    @st.composite
    def gen(draw):
        a = draw(val)
        b = draw(val)
        return f"{a} {b}\n"

    return gen()
