import hypothesis.strategies as st

EXAMPLES = [
    "A??C\n",
    "ABCBC\n",
    "????C?????B??????A???????\n",
    "???\n",
    "ABC\n",
    "CBA\n",
    "?AC?AC\n",
    "A" * 50 + "?" * 100 + "C" * 50 + "\n",
    "?" * 200 + "\n",
    "ABC?" * 50 + "\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        alpha = "ABC?"
    elif mode == 1:
        alpha = "?"
    elif mode == 2:
        alpha = "AB?C" + "??"
    else:
        alpha = draw(st.sampled_from(["ABC", "A?", "B?", "C?", "AC", "AB?C?"]))
    n = draw(st.integers(3, 200))
    chars = draw(st.lists(st.sampled_from(list(alpha)), min_size=n, max_size=n))
    return "".join(chars) + "\n"


def inputs():
    return _gen()
