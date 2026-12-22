from hypothesis import strategies as st

EXAMPLES = [
    "2 0\n1 3\n",
    "1 1\n50\n",
    "3 0\n1 1 1\n",
    "45 1\n17 55 85 55 74 20 90 67 40 70 39 89 91 50 16 24 14 43 24 66 25 9 89 71 41 16 53 13 61 15 85 72 62 67 42 26 36 66 4 87 59 91 4 25 26\n",
    "1 0\n1\n",
    "1 0\n100\n",
    "50 1\n" + " ".join(["100"] * 50) + "\n",
    "50 0\n" + " ".join(["99"] * 50) + "\n",
    "50 1\n" + " ".join(str((i % 100) + 1) for i in range(50)) + "\n",
    "4 1\n2 4 6 8\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=50))
    p = draw(st.integers(min_value=0, max_value=1))
    mode = draw(st.sampled_from(["any", "even", "odd", "small", "same", "max"]))
    if mode == "any":
        a = draw(st.lists(st.integers(1, 100), min_size=n, max_size=n))
    elif mode == "even":
        a = [2 * x for x in draw(st.lists(st.integers(1, 50), min_size=n, max_size=n))]
    elif mode == "odd":
        a = [2 * x - 1 for x in draw(st.lists(st.integers(1, 50), min_size=n, max_size=n))]
    elif mode == "small":
        a = draw(st.lists(st.integers(1, 3), min_size=n, max_size=n))
    elif mode == "same":
        v = draw(st.integers(1, 100))
        a = [v] * n
    else:
        a = draw(st.lists(st.integers(95, 100), min_size=n, max_size=n))
    return f"{n} {p}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
