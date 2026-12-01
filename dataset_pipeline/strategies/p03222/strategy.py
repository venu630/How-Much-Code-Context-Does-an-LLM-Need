import hypothesis.strategies as st

EXAMPLES = [
    "1 3 2\n",
    "1 3 1\n",
    "2 3 3\n",
    "2 3 1\n",
    "7 1 1\n",
    "15 8 5\n",
    "100 8 8\n",
    "100 8 1\n",
    "1 1 1\n",
    "100 2 2\n",
]


@st.composite
def _gen(draw):
    H = draw(st.one_of(
        st.integers(1, 100),
        st.integers(1, 5),
        st.sampled_from([1, 100]),
    ))
    W = draw(st.one_of(
        st.integers(1, 8),
        st.integers(3, 8),
        st.sampled_from([1, 8]),
    ))
    K = draw(st.one_of(
        st.integers(1, W),
        st.sampled_from([1, W]),
    ))
    return f"{H} {W} {K}\n"


def inputs():
    return _gen()
