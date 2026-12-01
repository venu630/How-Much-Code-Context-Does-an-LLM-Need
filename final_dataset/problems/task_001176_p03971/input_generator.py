import hypothesis.strategies as st

EXAMPLES = [
    "10 2 3\nabccabaabb\n",
    "12 5 2\ncabbabaacaba\n",
    "5 2 2\nccccc\n",
    "2 1 1\nab\n",
    "2 1 1\nbb\n",
    "3 1 1\naaa\n",
    "6 1 2\nbbbbbb\n",
    "200 50 50\n" + ("abc" * 67)[:200] + "\n",
    "200 100 100\n" + "b" * 200 + "\n",
    "7 3 1\nbabacab\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    a = draw(st.integers(min_value=1, max_value=n - 1))
    b = draw(st.integers(min_value=1, max_value=n - a))
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        alpha = "abc"
    elif mode == 1:
        alpha = "ab"
    elif mode == 2:
        alpha = "b"
    elif mode == 3:
        alpha = "a"
    else:
        alpha = "bc"
    s = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
    return f"{n} {a} {b}\n{s}\n"


def inputs():
    return _gen()
