import hypothesis.strategies as st

EXAMPLES = [
    "5\n6 9 4 2 11\n",
    "2\n100 0\n",
    "2\n1 0\n",
    "2\n0 1000000000\n",
    "3\n1000000000 500000000 0\n",
    "4\n1000000000 999999999 1 0\n",
    "6\n10 5 6 4 3 2\n",
    "3\n7 3 4\n",
    "5\n0 1 2 3 4\n",
    "4\n999999999 499999999 500000000 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.sampled_from(["small", "medium", "large", "clustered"]))
    if mode == "small":
        hi = max(n - 1, draw(st.integers(min_value=1, max_value=50)))
        elems = st.integers(min_value=0, max_value=hi)
    elif mode == "medium":
        elems = st.integers(min_value=0, max_value=10000)
    elif mode == "large":
        elems = st.integers(min_value=0, max_value=10**9)
    else:
        base = draw(st.integers(min_value=0, max_value=10**9 - 1000))
        elems = st.one_of(
            st.integers(min_value=base, max_value=base + 1000),
            st.integers(min_value=base // 2 - 500 if base // 2 >= 500 else 0,
                        max_value=base // 2 + 500),
            st.integers(min_value=0, max_value=10**9),
        )
    a = draw(st.lists(elems, min_size=n, max_size=n, unique=True))
    a = draw(st.permutations(a))
    return "%d\n%s\n" % (len(a), " ".join(map(str, a)))


def inputs():
    return _gen()
