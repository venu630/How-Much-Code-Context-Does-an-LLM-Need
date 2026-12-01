import hypothesis.strategies as st

EXAMPLES = [
    "3\n1 -1 2\n",
    "3\n1 1 1\n",
    "2\n5 -3\n",
    "2\n-10000 -10000\n",
    "4\n10000 10000 10000 10000\n",
    "5\n-1 -2 -3 -4 -5\n",
    "6\n0 0 0 0 0 0\n",
    "7\n-10000 10000 0 3 -3 10000 -10000\n",
    "200\n" + " ".join(str((i * 137) % 20001 - 10000) for i in range(200)) + "\n",
    "199\n" + " ".join(str(10000 - i) for i in range(199)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(2, 200)))
    mode = draw(st.sampled_from(["any", "pos", "neg", "small", "mixed"]))
    if mode == "any":
        el = st.integers(-10000, 10000)
    elif mode == "pos":
        el = st.integers(0, 10000)
    elif mode == "neg":
        el = st.integers(-10000, 0)
    elif mode == "small":
        el = st.integers(-3, 3)
    else:
        el = st.sampled_from([-10000, -1, 0, 1, 10000])
    a = draw(st.lists(el, min_size=n, max_size=n))
    return f"{n}\n{' '.join(map(str, a))}\n"


def inputs():
    return _gen()
