from hypothesis import strategies as st

EXAMPLES = [
    "4\nWWRR\n",
    "2\nRR\n",
    "8\nWRWWRWRR\n",
    "2\nWR\n",
    "2\nRW\n",
    "2\nWW\n",
    "3\nWRW\n",
    "200\n" + "W" * 100 + "R" * 100 + "\n",
    "200\n" + "WR" * 100 + "\n",
    "199\n" + "RWW" * 66 + "R\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 4))
    n = draw(st.integers(2, 200))
    if mode == 0:
        s = draw(st.text(alphabet="RW", min_size=n, max_size=n))
    elif mode == 1:
        # W block then R block
        k = draw(st.integers(0, n))
        s = "W" * k + "R" * (n - k)
    elif mode == 2:
        # biased probability
        p = draw(st.integers(1, 9))
        bits = draw(st.lists(st.integers(0, 9), min_size=n, max_size=n))
        s = "".join("R" if b < p else "W" for b in bits)
    elif mode == 3:
        # sorted-ish R...W with a few flips
        k = draw(st.integers(0, n))
        lst = list("R" * k + "W" * (n - k))
        flips = draw(st.lists(st.integers(0, n - 1), max_size=5))
        for f in flips:
            lst[f] = "R" if lst[f] == "W" else "W"
        s = "".join(lst)
    else:
        n = draw(st.integers(2, 8))
        s = draw(st.text(alphabet="RW", min_size=n, max_size=n))
    return f"{len(s)}\n{s}\n"


def inputs():
    return _gen()
