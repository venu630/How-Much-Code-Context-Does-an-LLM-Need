# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 3\n",
    "7 8\n",
    "1 1\n",
    "3 14\n",
    "500 500\n",
    "1 500\n",
    "500 1\n",
    "250 499\n",
]


def inputs():
    val = st.one_of(
        st.integers(min_value=1, max_value=500),
        st.sampled_from([1, 2, 499, 500]),
    )

    @st.composite
    def gen(draw):
        a = draw(val)
        b = draw(st.one_of(val, st.just(a)))
        return f"{a} {b}\n"

    return gen()
