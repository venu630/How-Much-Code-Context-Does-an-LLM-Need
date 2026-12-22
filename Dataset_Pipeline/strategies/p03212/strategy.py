import hypothesis.strategies as st

EXAMPLES = [
    "575\n",
    "3600\n",
    "999999999\n",
    "1\n",
    "357\n",
    "356\n",
    "777777777\n",
    "100000000\n",
    "753\n",
    "3577\n",
]


@st.composite
def _special(draw):
    L = draw(st.integers(min_value=1, max_value=9))
    first = draw(st.sampled_from("123456789" if draw(st.booleans()) else "357"))
    rest = draw(st.lists(st.sampled_from("0357" if draw(st.booleans()) else "0123456789"),
                         min_size=L - 1, max_size=L - 1))
    n = int(first + "".join(rest))
    if draw(st.booleans()):
        n += draw(st.sampled_from([-1, 1]))
    n = max(1, min(n, 999999999))
    return n


@st.composite
def _pow(draw):
    e = draw(st.integers(min_value=0, max_value=8))
    d = draw(st.sampled_from([-1, 0, 1]))
    n = 10 ** e + d
    return max(1, min(n, 999999999))


def inputs():
    return st.one_of(
        st.integers(min_value=1, max_value=999999999),
        st.integers(min_value=1, max_value=10000),
        _special(),
        _special(),
        _pow(),
    ).map(lambda n: f"{n}\n")
