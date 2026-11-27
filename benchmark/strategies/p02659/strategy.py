# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "198 1.10\n",
    "1 0.01\n",
    "1000000000000000 9.99\n",
    "0 0.00\n",
    "0 9.99\n",
    "1000000000000000 0.00\n",
    "999999999999999 1.01\n",
    "100 0.29\n",
    "1 9.99\n",
]


@st.composite
def _gen(draw):
    a = draw(st.one_of(
        st.integers(min_value=0, max_value=10**15),
        st.sampled_from([0, 1, 2, 99, 100, 10**15, 10**15 - 1, 123456789012345]),
        st.integers(min_value=0, max_value=1000),
    ))
    bi = draw(st.one_of(
        st.integers(min_value=0, max_value=999),
        st.sampled_from([0, 1, 10, 99, 100, 110, 29, 57, 999]),
    ))
    b = "%d.%02d" % (bi // 100, bi % 100)
    return "%d %s\n" % (a, b)


def inputs():
    return _gen()
