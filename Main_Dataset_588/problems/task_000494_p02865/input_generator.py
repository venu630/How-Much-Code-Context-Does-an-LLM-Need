from hypothesis import strategies as st

EXAMPLES = [
    "1 1\n",
    "4 1\n",
    "3 2\n",
    "1 1000000000\n",
    "200 1\n",
    "200 50\n",
    "150 100\n",
    "7 3\n",
    "2 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=200),
    ))
    # bias towards small K so the greedy loop runs (sum condition passes)
    k = draw(st.one_of(
        st.integers(min_value=1, max_value=max(1, n // 2 + 1)),
        st.integers(min_value=1, max_value=max(1, n)),
        st.integers(min_value=1, max_value=3 * n + 5),
        st.integers(min_value=1, max_value=10**9),
    ))
    return "%d %d\n" % (n, k)


def inputs():
    return _gen()
