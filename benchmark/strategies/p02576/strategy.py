# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "20 12 6\n",
    "1000 1 1000\n",
    "1 1 1\n",
    "1000 1000 1000\n",
    "1 1000 1\n",
    "999 1000 7\n",
    "1000 999 3\n",
    "24 12 6\n",
]


def inputs():
    v = st.one_of(st.integers(1, 1000), st.sampled_from([1, 2, 999, 1000]))

    @st.composite
    def gen(draw):
        n = draw(v)
        x = draw(v)
        t = draw(v)
        return f"{n} {x} {t}\n"

    return gen()
