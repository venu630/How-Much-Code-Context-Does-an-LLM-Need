from hypothesis import strategies as st

EXAMPLES = [
    "5 5\n3949 3774 3598 3469 3424\n",
    "5 3\n7 4 2 6 4\n",
    "1 1\n1\n",
    "1 1\n1000000000\n",
    "15 15\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n",
    "15 8\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15\n",
    "15 1\n15 14 13 12 11 10 9 8 7 6 5 4 3 2 1\n",
    "5 2\n7 7 7 7 7\n",
    "15 7\n5 1 9 3 3 8 2 10 1 6 4 7 2 9 5\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 15))
    k = draw(st.integers(1, n))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        a = draw(st.lists(st.integers(1, 7), min_size=n, max_size=n))
    elif mode == 1:
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    elif mode == 2:
        a = draw(st.lists(st.integers(10**9 - 20, 10**9), min_size=n, max_size=n))
    else:
        a = draw(st.lists(st.integers(1, 100), min_size=n, max_size=n))
        if draw(st.booleans()):
            a.sort(reverse=draw(st.booleans()))
    return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"


def inputs():
    return _gen()
