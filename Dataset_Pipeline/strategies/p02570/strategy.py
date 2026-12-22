from hypothesis import strategies as st

EXAMPLES = [
    "2\n2 4\n",
    "1\n2\n",
    "3\n6 10 14\n",
    "5\n10000 10000 10000 10000 10000\n",
    "2\n9998 2\n",
    "4\n3 9 27 81\n",
    "3\n9973 9973 9973\n",
    "6\n12 18 24 30 36 42\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=50))
    g = draw(st.one_of(
        st.sampled_from([2, 3, 5, 7, 6, 9973, 5000, 10000]),
        st.integers(min_value=2, max_value=10000),
    ))
    maxm = 10000 // g
    mults = draw(st.lists(st.integers(min_value=1, max_value=maxm),
                          min_size=n, max_size=n))
    vals = [g * m for m in mults]
    return f"{n}\n" + " ".join(map(str, vals)) + "\n"


def inputs():
    return _gen()
