# MASK_UNREACHABLE
from hypothesis import strategies as st

def _fmt(n, a):
    lines = [str(n)]
    for row in a:
        lines.append(" ".join(map(str, row)))
    return "\n".join(lines) + "\n"

def _sym(n, f):
    a = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            v = f(i, j)
            a[i][j] = v
            a[j][i] = v
    return a

EXAMPLES = [
    "3\n0 10 20\n10 0 -100\n20 -100 0\n",
    "2\n0 -10\n-10 0\n",
    "1\n0\n",
    "4\n0 1000000000 1000000000 1000000000\n1000000000 0 1000000000 1000000000\n1000000000 1000000000 0 -1\n1000000000 1000000000 -1 0\n",
    _fmt(12, _sym(12, lambda i, j: 10**9)),
    _fmt(12, _sym(12, lambda i, j: -10**9)),
    _fmt(13, _sym(13, lambda i, j: ((i * 7 + j * 13) % 19) - 9)),
    _fmt(10, _sym(10, lambda i, j: 10**9 if (i + j) % 2 == 0 else -10**9)),
]

@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=12))
    mode = draw(st.sampled_from(["small", "big", "extreme", "mixed"]))
    if mode == "small":
        vs = st.integers(min_value=-10, max_value=10)
    elif mode == "big":
        vs = st.integers(min_value=-10**9, max_value=10**9)
    elif mode == "extreme":
        vs = st.sampled_from([-10**9, 10**9, 0, -1, 1])
    else:
        vs = st.one_of(st.integers(min_value=-10**9, max_value=10**9),
                       st.integers(min_value=-5, max_value=5))
    a = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            v = draw(vs)
            a[i][j] = v
            a[j][i] = v
    return _fmt(n, a)

def inputs():
    return _gen()
