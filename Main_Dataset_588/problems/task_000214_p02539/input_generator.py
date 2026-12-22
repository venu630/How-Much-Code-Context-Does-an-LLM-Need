import hypothesis.strategies as st

def _fmt(n, hs):
    return str(n) + "\n" + "".join(str(h) + "\n" for h in hs)

EXAMPLES = [
    "2\n1\n1\n2\n3\n",
    "5\n30\n10\n20\n40\n20\n10\n10\n30\n50\n60\n",
    "1\n1\n2\n",
    "1\n5\n5\n",
    _fmt(3, [7] * 6),
    _fmt(100, [1] * 100 + [100000] * 100),
    _fmt(100, list(range(1, 201))),
    _fmt(100, [(i % 7) + 1 for i in range(200)]),
    _fmt(50, [1] * 51 + [2] * 49),
    _fmt(4, [100000, 1, 100000, 1, 100000, 2, 2, 3]),
]

@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 100)))
    m = 2 * n
    mode = draw(st.integers(0, 9))
    if mode == 0:
        h = draw(st.integers(1, 100000))
        hs = [h] * m
    else:
        if mode <= 5:
            k = draw(st.integers(2, 6))
        else:
            k = draw(st.integers(2, 200))
        pool = draw(st.lists(st.integers(1, 100000), min_size=k, max_size=k, unique=True))
        hs = draw(st.lists(st.sampled_from(pool), min_size=m, max_size=m))
        # ensure at least two distinct heights most of the time
        if len(set(hs)) < 2 and m >= 2:
            hs[0] = pool[0]
            hs[-1] = pool[1]
            hs = draw(st.permutations(hs))
    return _fmt(n, list(hs))

def inputs():
    return _gen()
