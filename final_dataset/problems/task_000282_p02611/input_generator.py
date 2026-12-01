from hypothesis import strategies as st

EXAMPLES = [
    "4\n4\n6\n10\n1000000000\n",
    "1\n1\n",
    "1\n1000000000\n",
    "5\n1\n2\n3\n5\n7\n",
    "3\n536870912\n536870911\n999999999\n",
    "10\n1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n",
    "2\n15\n16\n",
    "4\n1023\n1024\n999999937\n123456789\n",
]


def _n():
    return st.one_of(
        st.integers(min_value=1, max_value=30),
        st.integers(min_value=1, max_value=1000),
        st.integers(min_value=1, max_value=10**9),
        st.integers(min_value=0, max_value=29).map(lambda k: 2 ** k),
        st.integers(min_value=1, max_value=29).map(lambda k: 2 ** k - 1),
        st.integers(min_value=10**9 - 100, max_value=10**9),
    )


@st.composite
def _gen(draw):
    t = draw(st.integers(min_value=1, max_value=100))
    ns = draw(st.lists(_n(), min_size=t, max_size=t))
    return str(t) + "\n" + "".join(str(x) + "\n" for x in ns)


def inputs():
    return _gen()
