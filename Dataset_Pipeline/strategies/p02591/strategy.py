# MASK_UNREACHABLE
import hypothesis.strategies as st


def _fmt(H, P):
    return f"{H}\n{' '.join(map(str, P))}\n"


EXAMPLES = [
    "3\n2 3 1 4\n",
    "2\n1 2\n",
    "2\n2 1\n",
    "5\n6 14 15 7 12 16 5 4 11 9 3 10 8 2 13 1\n",
    _fmt(8, list(range(1, 129))),
    _fmt(8, list(range(128, 0, -1))),
    _fmt(4, [1, 3, 5, 7, 2, 4, 6, 8]),
    _fmt(7, [((i * 37) % 64) + 1 for i in range(64)]),
    _fmt(6, [((i * 13) % 32) + 1 for i in range(32)]),
]


@st.composite
def _gen(draw):
    H = draw(st.integers(min_value=2, max_value=8))
    L = 1 << (H - 1)
    kind = draw(st.integers(min_value=0, max_value=4))
    if kind == 0:
        P = list(range(1, L + 1))
    elif kind == 1:
        P = list(range(L, 0, -1))
    else:
        P = draw(st.permutations(list(range(1, L + 1))))
    return _fmt(H, P)


def inputs():
    return _gen()
