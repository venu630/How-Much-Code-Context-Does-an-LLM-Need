import hypothesis.strategies as st

EXAMPLES = [
    "3\n011\n",
    "23\n00110111001011011001110\n",
    "1\n0\n",
    "1\n1\n",
    "5\n00000\n",
    "5\n00001\n",
    "5\n10000\n",
    "6\n001000\n",
    "2\n11\n",
    "200\n" + "0" * 199 + "1" + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["zero", "one", "one_last", "one_first", "two", "random", "dense"]))
    if mode == "zero":
        s = "0" * n
    elif mode in ("one", "one_last", "one_first"):
        if mode == "one_last":
            p = n - 1
        elif mode == "one_first":
            p = 0
        else:
            p = draw(st.integers(min_value=0, max_value=n - 1))
        s = "0" * p + "1" + "0" * (n - p - 1)
    elif mode == "two" and n >= 2:
        ps = draw(st.lists(st.integers(min_value=0, max_value=n - 1), min_size=2, max_size=2, unique=True))
        lst = ["0"] * n
        for p in ps:
            lst[p] = "1"
        s = "".join(lst)
    elif mode == "dense":
        s = "".join(draw(st.lists(st.sampled_from("0111"), min_size=n, max_size=n)))
    else:
        s = "".join(draw(st.lists(st.sampled_from("01"), min_size=n, max_size=n)))
    return f"{n}\n{s}\n"


def inputs():
    return _gen()
