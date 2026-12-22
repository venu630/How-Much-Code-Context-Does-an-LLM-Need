# MASK_UNREACHABLE
from hypothesis import strategies as st

MAXV = 10**12

EXAMPLES = [
    "3 7\n1 6 3\n",
    "4 9\n7 4 0 3\n",
    "1 0\n1000000000000\n",
    "1 0\n0\n",
    "1 1000000000000\n0\n",
    "5 1000000000000\n1000000000000 1000000000000 1000000000000 1000000000000 1000000000000\n",
    "2 1\n0 0\n",
    "3 549755813887\n1 2 4\n",
    "4 1099511627776\n1099511627775 0 1 549755813888\n",
]


def _val():
    return st.one_of(
        st.integers(min_value=0, max_value=MAXV),
        st.integers(min_value=0, max_value=16),
        st.sampled_from([0, 1, MAXV, 2**39, 2**39 - 1, 2**40 - 1, 2**20]),
        st.integers(min_value=0, max_value=40).map(lambda b: (1 << b) - 1),
        st.integers(min_value=0, max_value=39).map(lambda b: 1 << b),
    )


@st.composite
def _input(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    k = draw(_val())
    a = draw(st.lists(_val(), min_size=n, max_size=n))
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _input()
