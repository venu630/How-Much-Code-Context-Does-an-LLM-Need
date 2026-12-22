from hypothesis import strategies as st

EXAMPLES = [
    "6 1\nLRLRRL\n",
    "13 3\nLRRLRLRRLRLLR\n",
    "10 1\nLLLLLRRRRR\n",
    "9 2\nRRRLRLRLL\n",
    "1 1\nL\n",
    "2 1\nRL\n",
    "2 5\nLR\n",
    "5 100000\nRLRLR\n",
    "7 2\nRRRRRRR\n",
    "200 3\n" + ("RL" * 100) + "\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 4))
    n = draw(st.integers(1, 200))
    if mode == 0:
        # random string
        s = "".join(draw(st.lists(st.sampled_from("LR"), min_size=n, max_size=n)))
    elif mode == 1:
        # block structure
        blocks = draw(st.lists(st.integers(1, 10), min_size=1, max_size=30))
        first = draw(st.sampled_from("LR"))
        other = "R" if first == "L" else "L"
        parts = []
        for i, b in enumerate(blocks):
            parts.append((first if i % 2 == 0 else other) * b)
        s = "".join(parts)
    elif mode == 2:
        # alternating
        start = draw(st.sampled_from("LR"))
        s = "".join(start if i % 2 == 0 else ("R" if start == "L" else "L") for i in range(n))
    elif mode == 3:
        # ensure RL present with differing ends
        a = draw(st.sampled_from(["L", "R"]))
        b = "R" if a == "L" else "L"
        mid = "".join(draw(st.lists(st.sampled_from("LR"), min_size=0, max_size=196)))
        s = a + mid + "RL" + b
    else:
        # small
        n = draw(st.integers(1, 6))
        s = "".join(draw(st.lists(st.sampled_from("LR"), min_size=n, max_size=n)))
    n = len(s)
    kmode = draw(st.integers(0, 2))
    if kmode == 0:
        k = draw(st.integers(1, 5))
    elif kmode == 1:
        k = draw(st.integers(1, max(1, n)))
    else:
        k = draw(st.integers(1, 100000))
    return f"{n} {k}\n{s}\n"


def inputs():
    return _gen()
