# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(L, T, xs, ws):
    lines = [f"{len(xs)} {L} {T}"]
    for x, w in zip(xs, ws):
        lines.append(f"{x} {w}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 8 3\n0 1\n3 2\n6 1\n",
    "4 20 9\n7 2\n9 1\n12 1\n18 1\n",
    "1 1 1\n0 1\n",
    "1 1 1000000000\n0 2\n",
    "2 2 1000000000\n0 1\n1 2\n",
    "3 1000000000 1000000000\n0 2\n500000000 1\n999999999 2\n",
    "5 5 7\n0 1\n1 1\n2 1\n3 1\n4 1\n",
    "5 10 13\n0 2\n2 2\n4 2\n6 2\n8 2\n",
    "4 7 3\n1 2\n2 1\n5 2\n6 1\n",
]


@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 3))
    if kind == 0:
        L = draw(st.integers(1, 10))
    elif kind == 1:
        L = draw(st.integers(1, 300))
    elif kind == 2:
        L = draw(st.integers(1, 10**6))
    else:
        L = draw(st.integers(1, 10**9))

    maxn = min(200, L)
    xs = draw(st.lists(st.integers(0, L - 1), min_size=1, max_size=maxn, unique=True))
    xs.sort()
    n = len(xs)

    tk = draw(st.integers(0, 2))
    if tk == 0:
        T = draw(st.integers(1, 20))
    elif tk == 1:
        T = draw(st.integers(1, max(1, 3 * L)))
    else:
        T = draw(st.integers(1, 10**9))
    T = max(1, min(T, 10**9))

    mode = draw(st.integers(0, 3))
    if mode == 0:
        ws = [1] * n
    elif mode == 1:
        ws = [2] * n
    else:
        ws = draw(st.lists(st.integers(1, 2), min_size=n, max_size=n))
    return _fmt(L, T, xs, ws)


def inputs():
    return _gen()
