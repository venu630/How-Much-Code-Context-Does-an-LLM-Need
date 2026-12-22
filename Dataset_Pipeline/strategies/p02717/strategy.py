# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "1 2 3\n",
    "100 100 100\n",
    "41 59 31\n",
    "1 1 1\n",
    "100 1 50\n",
    "1 100 1\n",
    "99 100 98\n",
    "7 7 100\n",
]


def inputs():
    v = st.one_of(
        st.integers(min_value=1, max_value=100),
        st.sampled_from([1, 2, 99, 100]),
    )

    @st.composite
    def gen(draw):
        x = draw(v)
        y = draw(v)
        z = draw(v)
        return f"{x} {y} {z}\n"

    return gen()
