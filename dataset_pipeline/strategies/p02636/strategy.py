import hypothesis.strategies as st

EXAMPLES = [
    "0\n",
    "1\n",
    "01\n",
    "000\n",
    "101\n",
    "0001\n",
    "110001\n",
    "11101111011111000000000110000001111100011111000000001111111110000000111111111\n",
    "0" * 50 + "\n",
    "01" * 30 + "\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 9))
    if mode == 0:
        n = draw(st.integers(1, 2))
    elif mode <= 6:
        n = draw(st.integers(3, 20))
    else:
        n = draw(st.integers(20, 70))
    kind = draw(st.integers(0, 4))
    if kind == 0:
        c = draw(st.sampled_from("01"))
        s = c * n
    elif kind == 1:
        # runs of characters
        s = ""
        c = draw(st.sampled_from("01"))
        while len(s) < n:
            r = draw(st.integers(1, max(1, n // 3)))
            s += c * r
            c = "1" if c == "0" else "0"
        s = s[:n]
    elif kind == 2:
        start = draw(st.integers(0, 1))
        s = "".join("01"[(i + start) % 2] for i in range(n))
    else:
        s = "".join(draw(st.lists(st.sampled_from("01"), min_size=n, max_size=n)))
    return s + "\n"


def inputs():
    return _gen()
