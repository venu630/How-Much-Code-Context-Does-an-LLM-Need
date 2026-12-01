# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(H, W, A, B):
    lines = [f"{H} {W}"]
    for r in A:
        lines.append(" ".join(map(str, r)))
    for r in B:
        lines.append(" ".join(map(str, r)))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "2 2\n1 2\n3 4\n3 4\n2 1\n",
    "2 3\n1 10 80\n80 10 1\n1 2 3\n4 5 6\n",
    "2 2\n0 0\n0 0\n0 0\n0 1\n",
    "2 2\n80 80\n80 80\n0 0\n0 0\n",
    _fmt(6, 6, [[80] * 6 for _ in range(6)], [[0] * 6 for _ in range(6)]),
    _fmt(6, 6, [[(i * 7 + j * 13) % 81 for j in range(6)] for i in range(6)],
         [[(i * 11 + j * 3) % 81 for j in range(6)] for i in range(6)]),
    _fmt(10, 10, [[(i + 2 * j) % 11 for j in range(10)] for i in range(10)],
         [[(3 * i + j) % 11 for j in range(10)] for i in range(10)]),
    _fmt(2, 6, [[5, 5, 5, 5, 5, 5], [5, 5, 5, 5, 5, 5]],
         [[5, 5, 5, 5, 5, 5], [5, 5, 5, 5, 5, 4]]),
    _fmt(7, 2, [[1, 2]] * 7, [[2, 1]] * 7),
]


@st.composite
def _gen(draw):
    big = draw(st.booleans())
    if big:
        H = draw(st.integers(2, 10))
        W = draw(st.integers(2, 10))
        cap = 10
    else:
        H = draw(st.integers(2, 6))
        W = draw(st.integers(2, 6))
        cap = draw(st.sampled_from([1, 2, 5, 20, 80, 80]))
    val = st.integers(0, cap)
    A = [[draw(val) for _ in range(W)] for _ in range(H)]
    B = [[draw(val) for _ in range(W)] for _ in range(H)]
    if all(A[i][j] == B[i][j] for i in range(H) for j in range(W)):
        i = draw(st.integers(0, H - 1))
        j = draw(st.integers(0, W - 1))
        if A[i][j] + 1 <= cap:
            B[i][j] = A[i][j] + 1
        else:
            B[i][j] = A[i][j] - 1
    return _fmt(H, W, A, B)


def inputs():
    return _gen()
