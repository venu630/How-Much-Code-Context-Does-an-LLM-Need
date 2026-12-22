from hypothesis import strategies as st

EXAMPLES = [
    "3 5\n",
    "4 5\n",
    "5 5\n",
    "100000 2\n",
    "100000 100000\n",
    "2 2\n",
    "2 100000\n",
    "99999 99997\n",
]


@st.composite
def _gen(draw):
    def val():
        return draw(st.one_of(
            st.integers(2, 10),
            st.integers(2, 100000),
            st.sampled_from([2, 3, 4, 5, 6, 99998, 99999, 100000]),
            st.integers(1, 33333).map(lambda x: 3 * x),
        ))
    h = val()
    w = val()
    return f"{h} {w}\n"


def inputs():
    return _gen()
