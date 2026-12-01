# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "1 3 4\n",
    "3 2 3\n",
    "1 1 1\n",
    "100 100 100\n",
    "1 100 1\n",
    "100 1 100\n",
    "50 50 1\n",
    "1 2 100\n",
]


def inputs():
    v = st.one_of(st.integers(min_value=1, max_value=100), st.sampled_from([1, 2, 99, 100]))

    @st.composite
    def gen(draw):
        p = draw(v)
        q = draw(v)
        r = draw(v)
        return f"{p} {q} {r}\n"

    return gen()
