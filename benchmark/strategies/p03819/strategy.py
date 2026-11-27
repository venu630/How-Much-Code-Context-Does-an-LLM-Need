import hypothesis.strategies as st

EXAMPLES = [
    "3 3\n1 2\n2 3\n3 3\n",
    "7 9\n1 7\n5 9\n5 7\n5 9\n1 1\n6 8\n3 4\n",
    "1 1\n1 1\n",
    "1 5\n1 5\n",
    "5 1\n1 1\n1 1\n1 1\n1 1\n1 1\n",
    "4 100000\n1 100000\n50000 50000\n99999 100000\n1 1\n",
    "6 10\n2 3\n4 4\n5 9\n10 10\n1 10\n3 8\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        M = draw(st.integers(1, 10))
    elif mode == 1:
        M = draw(st.integers(1, 200))
    elif mode == 2:
        M = draw(st.integers(1, 1000))
    else:
        M = draw(st.integers(1, 100000))
    N = draw(st.integers(1, 200))
    lines = []
    for _ in range(N):
        kind = draw(st.integers(0, 3))
        if kind == 0:
            l = draw(st.integers(1, M))
            r = draw(st.integers(l, M))
        elif kind == 1:
            # short interval
            l = draw(st.integers(1, M))
            r = min(M, l + draw(st.integers(0, 3)))
        elif kind == 2:
            # boundary values
            l = draw(st.sampled_from([1, M]))
            r = draw(st.sampled_from([l, M]))
            if r < l:
                r = l
        else:
            # long interval
            r = draw(st.integers(1, M))
            l = draw(st.integers(1, max(1, min(r, 3))))
        lines.append(f"{l} {r}")
    return f"{N} {M}\n" + "\n".join(lines) + "\n"


def inputs():
    return _gen()
