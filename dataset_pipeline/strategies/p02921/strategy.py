from hypothesis import strategies as st

EXAMPLES = [
    "4 10\n",
    "8 9\n",
    "8 8\n",
    "2 1\n",
    "2 20\n",
    "20 20\n",
    "20 1\n",
    "3 2\n",
    "5 17\n",
]


def inputs():
    @st.composite
    def build(draw):
        a = draw(st.integers(min_value=2, max_value=20))
        mode = draw(st.integers(0, 4))
        if mode == 0:
            b = draw(st.integers(min_value=1, max_value=20))
        else:
            b = draw(st.integers(min_value=2, max_value=20))
        return "%d %d\n" % (a, b)

    return build()
