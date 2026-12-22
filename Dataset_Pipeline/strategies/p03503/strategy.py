# MASK_UNREACHABLE
from hypothesis import strategies as st

def _fmt(F, P):
    lines = [str(len(F))]
    for r in F:
        lines.append(" ".join(map(str, r)))
    for r in P:
        lines.append(" ".join(map(str, r)))
    return "\n".join(lines) + "\n"

EXAMPLES = [
    "1\n1 1 0 1 0 0 0 1 0 1\n3 4 5 6 7 8 9 -2 -3 4 -2\n",
    "2\n1 1 1 1 1 0 0 0 0 0\n0 0 0 0 0 1 1 1 1 1\n0 -2 -2 -2 -2 -2 -1 -1 -1 -1 -1\n0 -2 -2 -2 -2 -2 -1 -1 -1 -1 -1\n",
    "3\n1 1 1 1 1 1 0 0 1 1\n0 1 0 1 1 1 1 0 1 0\n1 0 1 1 0 1 0 1 0 1\n-8 6 -2 -8 -8 4 8 7 -6 2 2\n-9 2 0 1 7 -5 0 -2 -6 5 5\n6 -6 7 -9 6 -5 8 0 -9 -7 -7\n",
    "1\n1 1 1 1 1 1 1 1 1 1\n-10000000 -10000000 -10000000 -10000000 -10000000 -10000000 -10000000 -10000000 -10000000 -10000000 -10000000\n",
    "1\n0 0 0 0 0 0 0 0 0 1\n10000000 -10000000 0 0 0 0 0 0 0 0 0\n",
    _fmt([[1] * 10 for _ in range(100)], [[10000000] * 11 for _ in range(100)]),
    _fmt([[(i + j) % 2 if (i + j) % 3 else 1 for j in range(10)] for i in range(100)],
         [[((i * 7 + j * 13) % 21 - 10) * 1000000 for j in range(11)] for i in range(100)]),
]

@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 100)))
    F = []
    for _ in range(n):
        row = draw(st.lists(st.integers(0, 1), min_size=10, max_size=10))
        if sum(row) == 0:
            row[draw(st.integers(0, 9))] = 1
        F.append(row)
    val = st.one_of(st.integers(-10, 10), st.integers(-10**7, 10**7),
                    st.sampled_from([-10**7, 10**7, 0]))
    P = [draw(st.lists(val, min_size=11, max_size=11)) for _ in range(n)]
    return _fmt(F, P)

def inputs():
    return _gen()
