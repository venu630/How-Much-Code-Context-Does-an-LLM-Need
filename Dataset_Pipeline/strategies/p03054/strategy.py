from hypothesis import strategies as st

EXAMPLES = [
    "2 3 3\n2 2\nRRL\nLUD\n",
    "4 3 5\n2 2\nUDRRR\nLLDUD\n",
    "5 6 11\n2 1\nRLDRRUDDLRL\nURRDRLLDLRD\n",
    "2 2 2\n1 1\nLL\nRR\n",
    "2 2 2\n1 1\nRD\nLU\n",
    "200000 200000 200\n100000 100000\n" + "R" * 200 + "\n" + "L" * 200 + "\n",
    "2 2 200\n2 2\n" + "LU" * 100 + "\n" + "RD" * 100 + "\n",
    "3 200000 6\n2 199999\nRRRRRR\nLLLLLL\n",
    "5 5 8\n3 3\nUUDDLLRR\nDDUURRLL\n",
    "2 2 4\n1 2\nUUUU\nUUUU\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        h = draw(st.integers(2, 6))
        w = draw(st.integers(2, 6))
    elif mode == 1:
        h = draw(st.integers(2, 30))
        w = draw(st.integers(2, 30))
    elif mode == 2:
        h = draw(st.integers(2, 200000))
        w = draw(st.integers(2, 200000))
    else:
        h = draw(st.sampled_from([2, 3, 200000]))
        w = draw(st.sampled_from([2, 3, 200000]))
    n = draw(st.integers(2, 200))
    sr = draw(st.integers(1, h))
    sc = draw(st.integers(1, w))
    alpha_s = draw(st.sampled_from(["LRUD", "LR", "UD", "L", "R", "U", "D", "LU", "RD"]))
    alpha_t = draw(st.sampled_from(["LRUD", "LR", "UD", "L", "R", "U", "D", "LU", "RD"]))
    s = "".join(draw(st.lists(st.sampled_from(list(alpha_s)), min_size=n, max_size=n)))
    t = "".join(draw(st.lists(st.sampled_from(list(alpha_t)), min_size=n, max_size=n)))
    return f"{h} {w} {n}\n{sr} {sc}\n{s}\n{t}\n"


def inputs():
    return _gen()
