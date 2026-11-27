# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n9\n99\n123\n",
    "2\n999999\n1000000\n",
    "1\n0\n",
    "1\n10\n",
    "5\n1024\n2012\n100000\n99999\n10\n",
    "10\n0\n1\n9\n11\n100\n101\n909\n90909\n999\n1000000\n",
    "100\n" + "".join(f"{(i * 9973) % 1000001}\n" for i in range(100)),
]

_special = [0, 1, 9, 10, 11, 99, 100, 101, 999, 1000, 1024, 2012, 9999, 99999,
            100000, 999999, 1000000, 909090, 505050, 123456]

def _num():
    return st.one_of(
        st.integers(0, 10**6),
        st.integers(0, 9),
        st.integers(10, 999),
        st.sampled_from(_special),
    )

@st.composite
def _gen(draw):
    q = draw(st.integers(1, 100))
    xs = draw(st.lists(_num(), min_size=q, max_size=q))
    return f"{q}\n" + "".join(f"{x}\n" for x in xs)

def inputs():
    return _gen()
