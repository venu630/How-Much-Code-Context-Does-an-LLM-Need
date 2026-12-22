from hypothesis import strategies as st

def _fmt(n, k, arr):
    return f"{n} {k}\n" + "".join(f"{x}\n" for x in arr)

EXAMPLES = [
    "3 6\n7\n5\n7\n",
    "1 2\n1\n",
    "7 26\n10\n20\n30\n40\n30\n20\n10\n",
    "1 1\n1\n",
    "1 1000000000\n1000000000\n",
    _fmt(10, 5, [5] * 10),
    _fmt(8, 3, [2, 4, 2, 4, 2, 4, 2, 4]),
    _fmt(200, 500000000, [1000000000 if i % 3 == 0 else 1 for i in range(200)]),
    _fmt(50, 1000000000, list(range(1000000000, 999999950, -1))),
]

@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    mode = draw(st.sampled_from(["near", "wide", "small", "const"]))
    if mode == "near":
        k = draw(st.integers(1, 10**9))
        d = draw(st.integers(1, 3))
        arr = [max(1, min(10**9, k + draw(st.integers(-d, d)))) for _ in range(n)]
    elif mode == "wide":
        k = draw(st.integers(1, 10**9))
        arr = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    elif mode == "small":
        k = draw(st.integers(1, 10))
        arr = draw(st.lists(st.integers(1, 10), min_size=n, max_size=n))
    else:
        k = draw(st.integers(1, 10**9))
        v = draw(st.sampled_from([k, max(1, k - 1), min(10**9, k + 1)]))
        arr = [v] * n
    return _fmt(n, k, arr)

def inputs():
    return _gen()
