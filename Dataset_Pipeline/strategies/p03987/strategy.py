# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(p):
    return f"{len(p)}\n{' '.join(map(str, p))}\n"


EXAMPLES = [
    "3\n2 1 3\n",
    "4\n1 3 2 4\n",
    "8\n5 4 8 1 2 6 7 3\n",
    "1\n1\n",
    "2\n2 1\n",
    _fmt(list(range(1, 201))),
    _fmt(list(range(200, 0, -1))),
    _fmt([1 + (i * 7) % 199 for i in range(199)]),
]


@st.composite
def _perm_input(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    kind = draw(st.integers(0, 4))
    if kind == 0:
        p = list(range(1, n + 1))
    elif kind == 1:
        p = list(range(n, 0, -1))
    else:
        p = draw(st.permutations(list(range(1, n + 1))))
    return _fmt(list(p))


def inputs():
    return _perm_input()
