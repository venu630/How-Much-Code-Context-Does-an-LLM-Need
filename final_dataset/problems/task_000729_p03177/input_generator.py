import hypothesis.strategies as st


def _fmt(n, k, mat):
    lines = [f"{n} {k}"]
    for row in mat:
        lines.append(" ".join(str(x) for x in row))
    return "\n".join(lines) + "\n"


def _full(n):
    return [[0 if i == j else 1 for j in range(n)] for i in range(n)]


def _zero(n):
    return [[0] * n for _ in range(n)]


def _cycle(n):
    return [[1 if (j == (i + 1) % n and i != j) else 0 for j in range(n)] for i in range(n)]


EXAMPLES = [
    "4 2\n0 1 0 0\n0 0 1 1\n0 0 0 1\n1 0 0 0\n",
    "3 3\n0 1 0\n1 0 1\n0 0 0\n",
    "6 2\n0 0 0 0 0 0\n0 0 1 0 0 0\n0 0 0 0 0 0\n0 0 0 0 1 0\n0 0 0 0 0 1\n0 0 0 0 0 0\n",
    "1 1\n0\n",
    "1 1000000000000000000\n0\n",
    "10 1000000000000000000\n0 0 1 1 0 0 0 1 1 0\n0 0 0 0 0 1 1 1 0 0\n0 1 0 0 0 1 0 1 0 1\n"
    "1 1 1 0 1 1 0 1 1 0\n0 1 1 1 0 1 0 1 1 1\n0 0 0 1 0 0 1 0 1 0\n0 0 0 1 1 0 0 1 0 1\n"
    "1 0 0 0 1 0 1 0 0 0\n0 0 0 0 0 1 0 0 0 0\n1 0 1 1 1 0 1 1 1 0\n",
    _fmt(50, 10**18, _full(50)),
    _fmt(50, 1, _zero(50)),
    _fmt(7, 999999999999999999, _cycle(7)),
    _fmt(2, 1, _full(2)),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 50), st.sampled_from([1, 2, 50])))
    k = draw(st.one_of(
        st.integers(1, 10),
        st.integers(1, 10**18),
        st.sampled_from([1, 2, 10**18, 10**18 - 1, 2**59, 2**59 - 1]),
    ))
    kind = draw(st.sampled_from(["random", "random", "random", "full", "zero", "cycle", "sparse"]))
    if kind == "full":
        mat = _full(n)
    elif kind == "zero":
        mat = _zero(n)
    elif kind == "cycle":
        mat = _cycle(n)
    else:
        if kind == "sparse":
            bit = st.sampled_from([0, 0, 0, 0, 0, 0, 1])
        else:
            bit = st.integers(0, 1)
        mat = []
        for i in range(n):
            row = draw(st.lists(bit, min_size=n, max_size=n))
            row[i] = 0
            mat.append(row)
    return _fmt(n, k, mat)


def inputs():
    return _gen()
