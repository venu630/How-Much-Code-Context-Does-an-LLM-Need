from hypothesis import strategies as st

EXAMPLES = [
    "2 2\n1 3\n3 1\n",
    "2 2\n1 1\n1 1\n",
    "4 4\n3 4 5 6\n3 4 5 6\n",
    "10 9\n9 6 5 7 5 9 8 5 6 7\n8 6 8 5 5 7 9 9 7\n",
    "20 20\n" + " ".join(["1"] * 20) + "\n" + " ".join(["1"] * 20) + "\n",
    "1 1\n1\n2\n",
    "1 1\n100000\n100000\n",
    "200 200\n" + " ".join(["7"] * 200) + "\n" + " ".join(["7"] * 200) + "\n",
    "150 120\n" + " ".join(str(i % 5 + 1) for i in range(150)) + "\n" + " ".join(str(i % 3 + 2) for i in range(120)) + "\n",
    "3 5\n1 2 3\n4 5 6 7 8\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 200)))
    m = draw(st.one_of(st.integers(1, 5), st.integers(1, 200)))
    mode = draw(st.sampled_from(["small", "small", "medium", "full"]))
    if mode == "small":
        hi = draw(st.integers(1, 4))
        vals = st.integers(1, hi)
    elif mode == "medium":
        hi = draw(st.integers(5, 50))
        vals = st.integers(1, hi)
    else:
        vals = st.one_of(st.integers(1, 10), st.integers(1, 100000))
    s = draw(st.lists(vals, min_size=n, max_size=n))
    t = draw(st.lists(vals, min_size=m, max_size=m))
    return f"{n} {m}\n" + " ".join(map(str, s)) + "\n" + " ".join(map(str, t)) + "\n"


def inputs():
    return _gen()
