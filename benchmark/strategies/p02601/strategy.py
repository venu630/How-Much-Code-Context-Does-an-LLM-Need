from hypothesis import strategies as st

EXAMPLES = [
    "7 2 5\n3\n",
    "7 4 2\n3\n",
    "1 2 3\n1\n",
    "7 7 7\n7\n",
    "1 1 1\n1\n",
    "7 1 1\n7\n",
    "7 1 1\n5\n",
    "3 2 1\n2\n",
    "1 1 1\n2\n",
    "5 5 5\n4\n",
]


def inputs():
    @st.composite
    def gen(draw):
        a = draw(st.integers(1, 7))
        b = draw(st.integers(1, 7))
        c = draw(st.integers(1, 7))
        k = draw(st.integers(1, 7))
        return f"{a} {b} {c}\n{k}\n"
    return gen()
