import hypothesis.strategies as st


def _fmt(rows):
    return str(len(rows)) + "\n" + "".join(f"{a} {b}\n" for a, b in rows)


EXAMPLES = [
    "5\n1 2\n6 6\n4 4\n3 3\n3 2\n",
    "5\n1 1\n2 2\n3 4\n5 5\n6 6\n",
    "6\n1 1\n2 2\n3 3\n4 4\n5 5\n6 6\n",
    "3\n1 1\n1 1\n1 1\n",
    "3\n1 2\n3 4\n5 6\n",
    "3\n1 1\n2 2\n3 4\n",
    _fmt([(i % 6 + 1, i % 6 + 1) for i in range(100)]),
    _fmt([((i % 6) + 1, (i % 6) + 1) if i % 3 != 2 else (1, 2) for i in range(100)]),
    _fmt([(1, 2)] * 97 + [(4, 4)] * 3),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(3, 8), st.integers(3, 100)))
    mode = draw(st.integers(0, 3))
    rows = []
    for _ in range(n):
        if mode == 0:
            a = draw(st.integers(1, 6))
            b = draw(st.integers(1, 6))
        else:
            dbl = draw(st.booleans()) if mode == 1 else draw(st.integers(0, 4)) > 0
            a = draw(st.integers(1, 6))
            if dbl:
                b = a
            else:
                b = draw(st.integers(1, 6).filter(lambda v: v != a))
        rows.append((a, b))
    if mode == 3 and n >= 3:
        # force a run of exactly 2 doublets sometimes, or insert a 3-run
        start = draw(st.integers(0, n - 3))
        length = draw(st.integers(2, 3))
        for k in range(start, min(n, start + length)):
            v = draw(st.integers(1, 6))
            rows[k] = (v, v)
    return _fmt(rows)


def inputs():
    return _gen()
