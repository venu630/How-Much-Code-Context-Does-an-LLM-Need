import hypothesis.strategies as st

EXAMPLES = [
    "??2??5\n",
    "?44\n",
    "7?4\n",
    "?6?42???8??2??06243????9??3???7258??5??7???????774????4?1??17???9?5?70???76???\n",
    "?\n",
    "5\n",
    "0\n",
    "?" * 200 + "\n",
    "0123456789" * 20 + "\n",
    "?0?5?9?" * 25 + "\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 4))
    if mode == 0:
        n = draw(st.integers(1, 6))
    else:
        n = draw(st.integers(1, 250))
    if mode == 1:
        alphabet = "?"
    elif mode == 2:
        alphabet = "0123456789"
    elif mode == 3:
        alphabet = draw(st.sampled_from(["0?", "5?", "9?", "05?", "?0123456789"]))
    else:
        alphabet = "0123456789??????"
    chars = draw(st.lists(st.sampled_from(alphabet), min_size=n, max_size=n))
    return "".join(chars) + "\n"


def inputs():
    return _gen()
