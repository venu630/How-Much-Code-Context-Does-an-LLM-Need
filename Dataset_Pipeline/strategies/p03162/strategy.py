import hypothesis.strategies as st


def _fmt(rows):
    lines = [str(len(rows))]
    for a, b, c in rows:
        lines.append(f"{a} {b} {c}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3\n10 40 70\n20 50 80\n30 60 90\n",
    "1\n100 10 1\n",
    "7\n6 7 8\n8 8 3\n2 5 2\n7 8 6\n4 6 8\n2 3 4\n7 5 1\n",
    "2\n1 1 1\n1 1 1\n",
    "2\n10000 1 1\n10000 1 1\n",
    _fmt([(10000, 10000, 10000)] * 200),
    _fmt([(10000, 1, 1) if i % 2 == 0 else (1, 1, 10000) for i in range(150)]),
    _fmt([(1, 1, 1)] * 1),
    _fmt([((i * 37) % 10000 + 1, (i * 91) % 10000 + 1, (i * 13) % 10000 + 1) for i in range(200)]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 3), st.integers(2, 20), st.integers(1, 200)))
    mode = draw(st.sampled_from(["small", "full", "bounds", "dominant"]))
    rows = []
    for _ in range(n):
        if mode == "small":
            v = st.integers(1, 10)
            rows.append((draw(v), draw(v), draw(v)))
        elif mode == "full":
            v = st.integers(1, 10000)
            rows.append((draw(v), draw(v), draw(v)))
        elif mode == "bounds":
            v = st.sampled_from([1, 2, 9999, 10000])
            rows.append((draw(v), draw(v), draw(v)))
        else:
            k = draw(st.integers(0, 2))
            r = [draw(st.integers(1, 100)) for _ in range(3)]
            r[k] = draw(st.integers(5000, 10000))
            rows.append(tuple(r))
    return _fmt(rows)


def inputs():
    return _gen()
