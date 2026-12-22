# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, rows):
    return str(n) + "\n" + "\n".join(" ".join(str(x) for x in r) for r in rows) + "\n"


EXAMPLES = [
    "3\n0 1 1\n1 0 1\n1 1 1\n",
    "4\n0 1 0 0\n0 0 0 1\n1 0 0 0\n0 0 1 0\n",
    "1\n0\n",
    "1\n1\n",
    _fmt(12, [[1] * 12 for _ in range(12)]),
    _fmt(15, [[1] * 15 for _ in range(15)]),
    _fmt(10, [[0] * 10 for _ in range(10)]),
    _fmt(8, [[1 if i == j else 0 for j in range(8)] for i in range(8)]),
    _fmt(14, [[(i * 7 + j * 3) % 2 for j in range(14)] for i in range(14)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=15))
    mode = draw(st.sampled_from(["random", "dense", "sparse", "full", "perm"]))
    rows = []
    if mode == "full":
        rows = [[1] * n for _ in range(n)]
    elif mode == "perm":
        perm = draw(st.permutations(list(range(n))))
        rows = [[1 if perm[i] == j else 0 for j in range(n)] for i in range(n)]
        # add some extra ones
        extra = draw(st.lists(st.tuples(st.integers(0, n - 1), st.integers(0, n - 1)), max_size=n))
        for (i, j) in extra:
            rows[i][j] = 1
    else:
        if mode == "dense":
            bit = st.sampled_from([1, 1, 1, 0])
        elif mode == "sparse":
            bit = st.sampled_from([0, 0, 0, 1])
        else:
            bit = st.integers(0, 1)
        for _ in range(n):
            rows.append(draw(st.lists(bit, min_size=n, max_size=n)))
    return _fmt(n, rows)


def inputs():
    return _gen()
