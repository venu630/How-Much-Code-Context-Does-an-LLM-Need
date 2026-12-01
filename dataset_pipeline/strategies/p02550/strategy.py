from hypothesis import strategies as st

EXAMPLES = [
    "6 2 1001\n",
    "1000 2 16\n",
    "10000000000 10 99959\n",
    "1 0 1\n",
    "10000000000 1 2\n",
    "10000000000 99999 100000\n",
    "5 3 7\n",
    "10000000000 2 1001\n",
    "7 1 100000\n",
    "9999999999 12345 99991\n",
]


@st.composite
def _gen(draw):
    m = draw(st.one_of(
        st.integers(min_value=1, max_value=20),
        st.integers(min_value=1, max_value=2000),
        st.integers(min_value=1, max_value=100000),
        st.sampled_from([1, 2, 3, 16, 1001, 99959, 99991, 100000, 65536, 99999]),
    ))
    x = draw(st.one_of(
        st.integers(min_value=0, max_value=m - 1),
        st.sampled_from([v for v in [0, 1, 2, m - 1] if 0 <= v < m]),
    ))
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=10**10),
        st.integers(min_value=10**9, max_value=10**10),
        st.sampled_from([10**10, 10**10 - 1, 1]),
    ))
    return f"{n} {x} {m}\n"


def inputs():
    return _gen()
