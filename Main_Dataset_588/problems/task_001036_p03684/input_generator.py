import hypothesis.strategies as st

EXAMPLES = [
    "3\n1 5\n3 9\n7 8\n",
    "6\n8 3\n4 9\n12 19\n18 1\n13 5\n7 6\n",
    "2\n0 0\n0 0\n",
    "2\n0 0\n1000000000 1000000000\n",
    "4\n5 5\n5 5\n5 5\n5 5\n",
    "5\n0 1000000000\n1 999999999\n2 999999998\n3 999999997\n4 999999996\n",
    "3\n1000000000 0\n0 1000000000\n500000000 500000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.sampled_from(["small", "large", "mixed", "dup"]))
    if mode == "small":
        c = st.integers(min_value=0, max_value=10)
    elif mode == "large":
        c = st.integers(min_value=0, max_value=10**9)
    elif mode == "dup":
        c = st.sampled_from([0, 1, 10**9])
    else:
        c = st.one_of(
            st.integers(min_value=0, max_value=100),
            st.integers(min_value=0, max_value=10**9),
            st.sampled_from([0, 10**9]),
        )
    pts = draw(st.lists(st.tuples(c, c), min_size=n, max_size=n))
    lines = [str(n)] + [f"{x} {y}" for x, y in pts]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
