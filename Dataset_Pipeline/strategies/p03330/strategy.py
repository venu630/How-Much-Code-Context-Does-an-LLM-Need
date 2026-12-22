# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, c, D, grid):
    lines = [f"{n} {c}"]
    for row in D:
        lines.append(" ".join(map(str, row)))
    for row in grid:
        lines.append(" ".join(map(str, row)))
    return "\n".join(lines) + "\n"


def _mkD(c, base=1, varying=True):
    D = []
    for i in range(c):
        row = []
        for j in range(c):
            if i == j:
                row.append(0)
            else:
                row.append(((i * 37 + j * 91 + 13) % 1000) + 1 if varying else base)
        D.append(row)
    return D


_sample = "2 3\n0 1 1\n1 0 1\n1 4 0\n1 2\n3 3\n"
_sample2 = ("4 3\n0 12 71\n81 0 53\n14 92 0\n1 1 2 1\n2 1 1 2\n"
            "2 2 1 3\n1 1 2 2\n")

EXAMPLES = [
    _sample,
    _sample2,
    _fmt(1, 3, _mkD(3, 1, False), [[1]]),
    _fmt(1, 30, _mkD(30), [[30]]),
    _fmt(3, 3, _mkD(3, 1000, False), [[1, 2, 3], [2, 3, 1], [3, 1, 2]]),
    _fmt(40, 30, _mkD(30), [[((i * 7 + j * 3) % 30) + 1 for j in range(40)] for i in range(40)]),
    _fmt(5, 4, _mkD(4), [[1] * 5 for _ in range(5)]),
    _fmt(2, 30, _mkD(30, 1000, False), [[30, 1], [15, 2]]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 45))
    c = draw(st.integers(3, 30))
    D = []
    small = draw(st.booleans())
    hi = draw(st.sampled_from([3, 1000])) if small else 1000
    for i in range(c):
        row = []
        for j in range(c):
            if i == j:
                row.append(0)
            else:
                row.append(draw(st.integers(1, hi)))
        D.append(row)
    mode = draw(st.integers(0, 2))
    if mode == 0:
        col = draw(st.integers(1, c))
        grid = [[col] * n for _ in range(n)]
    else:
        maxc = c if mode == 1 else min(c, 3)
        grid = [draw(st.lists(st.integers(1, maxc), min_size=n, max_size=n)) for _ in range(n)]
    return _fmt(n, c, D, grid)


def inputs():
    return _gen()
