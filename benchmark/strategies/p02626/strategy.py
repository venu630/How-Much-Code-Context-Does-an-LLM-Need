import hypothesis.strategies as st

MAXV = 10**12


def _fmt(arr):
    return f"{len(arr)}\n{' '.join(map(str, arr))}\n"


EXAMPLES = [
    "2\n5 3\n",
    "2\n3 5\n",
    "3\n1 1 2\n",
    "8\n10 9 8 7 6 5 4 3\n",
    "3\n4294967297 8589934593 12884901890\n",
    "3\n3 3 6\n",
    "3\n2 2 4\n",
    "4\n7 5 3 15\n",
    "3\n400000000000 400000000000 800000000000\n",
    "5\n12 4 9 9 16\n",
]


@st.composite
def _targeted(draw):
    # Build A = [a, b, c..., x] with xor(c..., x) == a + b so that T == S for i=1.
    small = draw(st.booleans())
    hi = 50 if small else 4 * 10**11
    a = draw(st.integers(2, hi))
    b = draw(st.integers(1, hi))
    if a & b == 0:
        b |= a & (-a)
    k = draw(st.integers(0, 6))
    cs = [draw(st.integers(1, 64 if small else MAXV)) for _ in range(k)]
    xc = 0
    for c in cs:
        xc ^= c
    x = (a + b) ^ xc
    if x == 0 or x > MAXV:
        cs = []
        x = a + b
    rest = [b] + cs + [x]
    rest = draw(st.permutations(rest))
    return _fmt([a] + list(rest))


@st.composite
def _random(draw):
    n = draw(st.integers(2, 200))
    hi = draw(st.sampled_from([3, 20, 1000, MAXV]))
    arr = [draw(st.integers(1, hi)) for _ in range(n)]
    return _fmt(arr)


@st.composite
def _zero_xor(draw):
    n = draw(st.integers(2, 50))
    hi = draw(st.sampled_from([20, MAXV // 2]))
    arr = [draw(st.integers(1, hi)) for _ in range(n - 1)]
    x = 0
    for v in arr:
        x ^= v
    if x == 0:
        x = arr[-1]
        arr.append(x)
        arr.append(x)
    else:
        arr.append(x)
    return _fmt(arr[:300])


def inputs():
    return st.one_of(
        _targeted(), _targeted(), _targeted(),
        _random(), _zero_xor(),
    )
