import hypothesis.strategies as st

EXAMPLES = [
    "3 2\n",
    "5 3\n",
    "31415 9265\n",
    "35897 932\n",
    "1 1\n",
    "1 2\n",
    "200000 200000\n",
    "200000 2\n",
    "199999 1\n",
    "100000 200000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(1, 20),
        st.integers(1, 200000),
        st.sampled_from([1, 2, 199999, 200000]),
    ))
    k = draw(st.one_of(
        st.integers(1, 20),
        st.integers(1, 100000).map(lambda x: 2 * x),
        st.integers(1, 200000),
        st.sampled_from([1, 2, 199999, 200000, n]),
    ))
    k = max(1, min(k, 200000))
    return f"{n} {k}\n"


def inputs():
    return _gen()
