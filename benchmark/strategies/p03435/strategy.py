# MASK_UNREACHABLE
from hypothesis import strategies as st

def _fmt(g):
    return "\n".join(" ".join(map(str, row)) for row in g) + "\n"

EXAMPLES = [
    "1 0 1\n2 1 2\n1 0 1\n",
    "2 2 2\n2 1 2\n2 2 2\n",
    "0 8 8\n0 8 8\n0 8 8\n",
    "1 8 6\n2 9 7\n0 7 7\n",
    "0 0 0\n0 0 0\n0 0 0\n",
    "100 100 100\n100 100 100\n100 100 100\n",
    "0 100 50\n0 100 50\n0 100 50\n",
    "100 0 0\n0 0 0\n0 0 0\n",
]

@st.composite
def _consistent(draw):
    a = [draw(st.integers(0, 100)) for _ in range(3)]
    mx = max(a)
    b = [draw(st.integers(-min(a), 100 - mx)) for _ in range(3)]
    return [[a[i] + b[j] for j in range(3)] for i in range(3)]

@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 2))
    if kind == 0:
        g = draw(_consistent())
    elif kind == 1:
        g = draw(_consistent())
        i = draw(st.integers(0, 2))
        j = draw(st.integers(0, 2))
        g[i][j] = draw(st.integers(0, 100))
    else:
        g = [[draw(st.integers(0, 100)) for _ in range(3)] for _ in range(3)]
    return _fmt(g)

def inputs():
    return _gen()
