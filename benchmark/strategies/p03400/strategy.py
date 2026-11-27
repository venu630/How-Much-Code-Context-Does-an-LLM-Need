# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n7 1\n2\n5\n10\n",
    "2\n8 20\n1\n10\n",
    "5\n30 44\n26\n18\n81\n18\n6\n",
    "1\n1 1\n1\n",
    "1\n100 100\n1\n",
    "100\n100 100\n" + "1\n" * 100,
    "100\n100 1\n" + "".join(f"{i}\n" for i in range(1, 101)),
    "3\n1 50\n100\n100\n100\n",
]


def inputs():
    val = st.one_of(st.integers(1, 100), st.sampled_from([1, 2, 99, 100]))

    @st.composite
    def gen(draw):
        n = draw(st.one_of(st.integers(1, 10), st.integers(1, 100), st.just(100)))
        d = draw(val)
        x = draw(val)
        a = draw(st.lists(val, min_size=n, max_size=n))
        return f"{n}\n{d} {x}\n" + "".join(f"{v}\n" for v in a)

    return gen()
