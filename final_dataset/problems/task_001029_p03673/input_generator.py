from hypothesis import strategies as st

EXAMPLES = [
    "4\n1 2 3 4\n",
    "3\n1 2 3\n",
    "1\n1000000000\n",
    "6\n0 6 7 6 7 0\n",
    "1\n0\n",
    "2\n5 5\n",
    "5\n0 0 0 0 0\n",
    "200\n" + " ".join(str((i * 7919) % 1000000001) for i in range(200)) + "\n",
    "199\n" + " ".join(str(1000000000 - i) for i in range(199)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 200)))
    val = st.one_of(
        st.integers(0, 10**9),
        st.integers(0, 10),
        st.sampled_from([0, 10**9]),
    )
    a = draw(st.lists(val, min_size=n, max_size=n))
    return f"{n}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
