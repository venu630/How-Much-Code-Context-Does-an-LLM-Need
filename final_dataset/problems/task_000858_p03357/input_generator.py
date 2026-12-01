from hypothesis import strategies as st

def _fmt(n, pairs):
    return str(n) + "\n" + "".join(f"{c} {a}\n" for c, a in pairs)

@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 30), st.integers(1, 100)))
    pairs = [("W", i) for i in range(1, n + 1)] + [("B", i) for i in range(1, n + 1)]
    mode = draw(st.integers(0, 9))
    if mode == 0:
        res = []
        for i in range(1, n + 1):
            res += [("W", i), ("B", i)]
    elif mode == 1:
        res = []
        for i in range(n, 0, -1):
            res += [("B", i), ("W", i)]
    elif mode == 2:
        res = [("W", i) for i in range(n, 0, -1)] + [("B", i) for i in range(n, 0, -1)]
    elif mode == 3:
        res = [("B", i) for i in range(1, n + 1)] + [("W", i) for i in range(1, n + 1)]
    else:
        res = draw(st.permutations(pairs))
    return _fmt(n, res)

def inputs():
    return _gen()

EXAMPLES = [
    "3\nB 1\nW 2\nB 3\nW 1\nW 3\nB 2\n",
    "4\nB 4\nW 4\nB 3\nW 3\nB 2\nW 2\nB 1\nW 1\n",
    "9\nW 3\nB 1\nB 4\nW 1\nB 5\nW 9\nW 2\nB 6\nW 5\nB 3\nW 8\nB 9\nW 7\nB 2\nB 8\nW 4\nW 6\nB 7\n",
    "1\nB 1\nW 1\n",
    "1\nW 1\nB 1\n",
    "2\nB 2\nB 1\nW 2\nW 1\n",
    _fmt(100, [("B", i) for i in range(100, 0, -1)] + [("W", i) for i in range(100, 0, -1)]),
    _fmt(100, [x for i in range(1, 101) for x in (("W", i), ("B", i))]),
]
