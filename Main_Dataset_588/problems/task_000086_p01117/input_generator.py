from hypothesis import strategies as st

EXAMPLES = [
    "5 2\n10 20 30 40 50\n15 25 35 45 55\n6 3\n10 20 30 15 25 35\n21 34 11 52 20 18\n31 15 42 10 21 19\n4 2\n0 0 0 0\n0 0 0 0\n0 0\n",
    "1 1\n0\n0 0\n",
    "1 1\n1000\n0 0\n",
    "3 1\n5 5 5\n0 0\n",
    "1 50\n" + "\n".join(["1000"] * 50) + "\n0 0\n",
    "200 2\n" + " ".join(["1000"] * 200) + "\n" + " ".join(str(i % 1001) for i in range(200)) + "\n0 0\n",
    "2 3\n0 1000\n1000 0\n500 500\n1 1\n7\n0 0\n",
    "4 50\n" + "\n".join(" ".join(str((i * 7 + j * 13) % 1001) for j in range(4)) for i in range(50)) + "\n0 0\n",
]


@st.composite
def _dataset(draw):
    n = draw(st.integers(min_value=1, max_value=40))
    m = draw(st.integers(min_value=1, max_value=min(50, max(1, 600 // n))))
    mode = draw(st.sampled_from(["any", "small", "max", "zero"]))
    if mode == "any":
        v = st.integers(min_value=0, max_value=1000)
    elif mode == "small":
        v = st.integers(min_value=0, max_value=3)
    elif mode == "max":
        v = st.sampled_from([999, 1000])
    else:
        v = st.just(0)
    rows = [draw(st.lists(v, min_size=n, max_size=n)) for _ in range(m)]
    lines = [f"{n} {m}"] + [" ".join(map(str, r)) for r in rows]
    return "\n".join(lines)


@st.composite
def _inputs(draw):
    k = draw(st.integers(min_value=1, max_value=4))
    ds = [draw(_dataset()) for _ in range(k)]
    return "\n".join(ds) + "\n0 0\n"


def inputs():
    return _inputs()
