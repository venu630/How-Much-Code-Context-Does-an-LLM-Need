import hypothesis.strategies as st

EXAMPLES = [
    "2\n1 5\n2 4\n3 6\n",
    "3\n1 1 1\n2 2 2\n3 3 3\n",
    "6\n3 14 159 2 6 53\n58 9 79 323 84 6\n2643 383 2 79 50 288\n",
    "1\n1\n1\n1\n",
    "1\n1\n2\n3\n",
    "1\n1000000000\n1000000000\n1000000000\n",
    "3\n5 5 5\n5 5 5\n5 5 5\n",
    "4\n10 20 30 40\n5 15 25 35\n1 2 3 4\n",
    "5\n1 2 3 4 5\n2 3 4 5 6\n3 4 5 6 7\n",
    "200\n" + " ".join(["1"] * 200) + "\n" + " ".join(["500000000"] * 200) + "\n" + " ".join(["1000000000"] * 200) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 30), st.integers(1, 200)))
    mode = draw(st.sampled_from(["small", "medium", "big", "layered"]))
    if mode == "small":
        v = st.integers(1, 5)
        A = draw(st.lists(v, min_size=n, max_size=n))
        B = draw(st.lists(v, min_size=n, max_size=n))
        C = draw(st.lists(v, min_size=n, max_size=n))
    elif mode == "medium":
        v = st.integers(1, 100)
        A = draw(st.lists(v, min_size=n, max_size=n))
        B = draw(st.lists(v, min_size=n, max_size=n))
        C = draw(st.lists(v, min_size=n, max_size=n))
    elif mode == "big":
        v = st.integers(1, 10**9)
        A = draw(st.lists(v, min_size=n, max_size=n))
        B = draw(st.lists(v, min_size=n, max_size=n))
        C = draw(st.lists(v, min_size=n, max_size=n))
    else:
        A = draw(st.lists(st.integers(1, 400), min_size=n, max_size=n))
        B = draw(st.lists(st.integers(200, 700), min_size=n, max_size=n))
        C = draw(st.lists(st.integers(500, 10**9), min_size=n, max_size=n))
    return "%d\n%s\n%s\n%s\n" % (
        n,
        " ".join(map(str, A)),
        " ".join(map(str, B)),
        " ".join(map(str, C)),
    )


def inputs():
    return _gen()
