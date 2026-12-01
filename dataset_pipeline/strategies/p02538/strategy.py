import hypothesis.strategies as st

EXAMPLES = [
    "8 5\n3 6 2\n1 4 7\n3 8 3\n2 2 2\n4 5 1\n",
    "1 1\n1 1 9\n",
    "1 3\n1 1 5\n1 1 2\n1 1 9\n",
    "2 4\n1 2 3\n1 1 4\n2 2 5\n1 2 9\n",
    "200000 1\n123 456 7\n",
    "16 6\n1 16 2\n5 12 3\n6 6 4\n1 8 5\n9 16 6\n7 10 7\n",
    "200 8\n1 200 9\n50 150 1\n100 100 5\n1 100 3\n101 200 4\n37 163 2\n64 128 8\n1 1 7\n",
    "7 7\n1 7 1\n2 6 2\n3 5 3\n4 4 4\n1 3 5\n5 7 6\n1 7 9\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 200), st.sampled_from([1, 2, 3, 4, 8, 16, 17, 64, 128, 200])))
    q = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    lines = [f"{n} {q}"]
    for _ in range(q):
        kind = draw(st.integers(0, 3))
        if kind == 0:
            l, r = 1, n
        elif kind == 1:
            l = draw(st.integers(1, n))
            r = l
        else:
            a = draw(st.integers(1, n))
            b = draw(st.integers(1, n))
            l, r = min(a, b), max(a, b)
        dd = draw(st.integers(1, 9))
        lines.append(f"{l} {r} {dd}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
