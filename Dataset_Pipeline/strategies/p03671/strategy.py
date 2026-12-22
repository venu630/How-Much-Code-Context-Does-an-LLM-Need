# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "700 600 780\n",
    "10000 10000 10000\n",
    "1 1 1\n",
    "1 10000 1\n",
    "10000 1 10000\n",
    "5 5 3\n",
    "1 2 3\n",
    "9999 10000 1\n",
]


def inputs():
    small = st.sampled_from([1, 2, 9999, 10000])
    val = st.one_of(st.integers(1, 10000), small, st.integers(1, 10))

    @st.composite
    def gen(draw):
        a = draw(val)
        b = draw(st.one_of(val, st.just(a)))
        c = draw(st.one_of(val, st.just(a), st.just(b)))
        return f"{a} {b} {c}\n"

    return gen()
