import hypothesis.strategies as st


def _derive(assign):
    # assign: list of booleans, True = sheep
    n = len(assign)
    out = []
    for i in range(n):
        same = assign[i - 1] == assign[(i + 1) % n]
        out.append('o' if assign[i] == same else 'x')
    return ''.join(out)


EXAMPLES = [
    "6\nooxoox\n",
    "3\noox\n",
    "10\noxooxoxoox\n",
    "3\nooo\n",
    "3\nxxx\n",
    "4\nxxxx\n",
    "5\nooooo\n",
    "200\n" + "o" * 200 + "\n",
    "199\n" + "ox" * 99 + "o\n",
    "7\nxoxxoxo\n",
]


@st.composite
def _random_s(draw):
    n = draw(st.integers(min_value=3, max_value=200))
    s = draw(st.text(alphabet="ox", min_size=n, max_size=n))
    return "%d\n%s\n" % (n, s)


@st.composite
def _solvable_s(draw):
    n = draw(st.integers(min_value=3, max_value=200))
    assign = draw(st.lists(st.booleans(), min_size=n, max_size=n))
    return "%d\n%s\n" % (n, _derive(assign))


@st.composite
def _small_s(draw):
    n = draw(st.integers(min_value=3, max_value=8))
    s = draw(st.text(alphabet="ox", min_size=n, max_size=n))
    return "%d\n%s\n" % (n, s)


def inputs():
    return st.one_of(_random_s(), _solvable_s(), _small_s())
