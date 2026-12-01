from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n5 1 4\n2 3\n1 5\n",
    "10 3\n1 8 5 7 100 4 52 33 13 5\n3 10\n4 30\n1 4\n",
    "3 2\n100 100 100\n3 99\n3 99\n",
    "11 3\n1 1 1 1 1 1 1 1 1 1 1\n3 1000000000\n4 1000000000\n3 1000000000\n",
    "1 1\n1\n1 1000000000\n",
    "1 1\n1000000000\n1 1\n",
    "5 4\n1 2 3 4 5\n5 10\n2 3\n1 4\n3 6\n",
    "6 3\n3 3 3 3 3 3\n6 3\n2 4\n1 2\n",
    "4 2\n1 1 2 2\n4 2\n4 3\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 60))
    m = draw(st.integers(1, 60))
    mode = draw(st.sampled_from(["small", "mid", "big"]))
    if mode == "small":
        lo, hi = 1, 10
    elif mode == "mid":
        lo, hi = 1, 1000
    else:
        lo, hi = 1, 10**9
    a = draw(st.lists(st.integers(lo, hi), min_size=n, max_size=n))
    # bias C upward so replacements happen
    cbias = draw(st.booleans())
    if cbias:
        cst = st.integers(max(lo, (lo + hi) // 2), hi)
    else:
        cst = st.integers(lo, hi)
    bc = draw(st.lists(st.tuples(st.integers(1, n), cst), min_size=m, max_size=m))
    lines = [f"{n} {m}", " ".join(map(str, a))]
    lines += [f"{b} {c}" for b, c in bc]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
