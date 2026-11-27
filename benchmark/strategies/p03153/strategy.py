import hypothesis.strategies as st

EXAMPLES = [
    "3 1\n1 100 1\n",
    "3 1000\n1 100 1\n",
    "6 14\n25 171 7 1 17 162\n",
    "12 5\n43 94 27 3 69 99 56 25 8 15 46 8\n",
    "1 1\n1\n",
    "2 1000000000\n1000000000 1000000000\n",
    "5 1\n1 1 1 1 1\n",
    "8 3\n5 4 3 2 1 2 3 4\n",
    "10 1\n10 9 8 7 6 5 4 3 2 1\n",
    "200 7\n" + " ".join(str((i * 37) % 101 + 1) for i in range(200)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(
        st.integers(min_value=2, max_value=8),
        st.integers(min_value=1, max_value=40),
        st.integers(min_value=2, max_value=200),
    ))
    d = draw(st.one_of(
        st.integers(min_value=1, max_value=10),
        st.integers(min_value=1, max_value=1000),
        st.integers(min_value=1, max_value=10**9),
    ))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        elem = st.integers(min_value=1, max_value=10)
    elif mode == 1:
        elem = st.integers(min_value=1, max_value=200)
    elif mode == 2:
        elem = st.integers(min_value=1, max_value=10**9)
    else:
        elem = st.sampled_from([1, 2, 1000000000])
    a = draw(st.lists(elem, min_size=n, max_size=n))
    return f"{n} {d}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
