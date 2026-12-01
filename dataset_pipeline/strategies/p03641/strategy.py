import hypothesis.strategies as st

def _fmt(p):
    return f"{len(p)}\n{' '.join(map(str, p))}\n"

EXAMPLES = [
    "4\n3 2 4 1\n",
    "2\n1 2\n",
    "2\n2 1\n",
    "8\n4 6 3 2 8 5 7 1\n",
    _fmt(list(range(1, 201))),
    _fmt(list(range(200, 0, -1))),
    _fmt([x for i in range(1, 51) for x in (i, 101 - i)]),
    _fmt([(i * 77) % 200 + 1 for i in range(200)]),
    "6\n6 5 4 3 2 1\n",
]

@st.composite
def _gen(draw):
    half = draw(st.one_of(st.integers(1, 5), st.integers(1, 100)))
    n = 2 * half
    mode = draw(st.integers(0, 9))
    base = list(range(1, n + 1))
    if mode == 0:
        p = base
    elif mode == 1:
        p = base[::-1]
    else:
        p = draw(st.permutations(base))
    return _fmt(list(p))

def inputs():
    return _gen()
