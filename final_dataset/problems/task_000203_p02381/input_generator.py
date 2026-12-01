from hypothesis import strategies as st

EXAMPLES = [
    "5\n70 80 100 90 20\n3\n80 80 80\n0\n",
    "1\n0\n0\n",
    "1\n100\n0\n",
    "2\n0 100\n0\n",
    "0\n",
    "200\n" + " ".join(["0", "100"] * 100) + "\n0\n",
    "4\n100 100 100 100\n3\n0 0 0\n2\n50 51\n0\n",
    "6\n1 2 3 4 5 6\n1\n37\n0\n",
]


@st.composite
def _dataset(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        vals = draw(st.lists(st.integers(0, 100), min_size=n, max_size=n))
    elif mode == 1:
        v = draw(st.integers(0, 100))
        vals = [v] * n
    elif mode == 2:
        vals = draw(st.lists(st.sampled_from([0, 100]), min_size=n, max_size=n))
    else:
        a = draw(st.integers(0, 99))
        vals = draw(st.lists(st.sampled_from([a, a + 1]), min_size=n, max_size=n))
    return "%d\n%s\n" % (n, " ".join(map(str, vals)))


@st.composite
def _all(draw):
    k = draw(st.integers(min_value=0, max_value=5))
    if k == 0 and draw(st.booleans()):
        k = 1
    parts = [draw(_dataset()) for _ in range(k)]
    return "".join(parts) + "0\n"


def inputs():
    return _all()
