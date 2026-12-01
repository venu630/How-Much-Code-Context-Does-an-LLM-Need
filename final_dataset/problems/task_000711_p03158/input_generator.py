import hypothesis.strategies as st

MAXV = 10**9

def fmt(A, X):
    return f"{len(A)} {len(X)}\n" + " ".join(map(str, A)) + "\n" + "".join(f"{x}\n" for x in X)

EXAMPLES = [
    "5 5\n3 5 7 11 13\n1\n4\n9\n10\n13\n",
    "4 3\n10 20 30 40\n2\n34\n34\n",
    "2 1\n1 2\n1\n",
    "2 3\n1 1000000000\n1\n1000000000\n500000000\n",
    "3 4\n1 2 3\n1\n2\n3\n1000000000\n",
    fmt(list(range(1, 201)), [1, 50, 100, 150, 200, 1000000000, 101, 99]),
    fmt([i * 5000000 for i in range(1, 200)], [1, 2500000, 500000000, 999999999, 1000000000, 7500001]),
    "6 6\n1 3 6 10 15 21\n2\n4\n8\n12\n18\n21\n",
]

@st.composite
def _gen(draw):
    n = draw(st.integers(2, 200))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        hi = draw(st.integers(n, max(n, 3 * n)))
    elif mode == 1:
        hi = draw(st.integers(n, 10**5))
    else:
        hi = MAXV
    A = sorted(draw(st.lists(st.integers(1, hi), min_size=n, max_size=n, unique=True)))
    q = draw(st.integers(1, 200))
    X = []
    for _ in range(q):
        k = draw(st.integers(0, 4))
        if k == 0:
            x = draw(st.integers(1, MAXV))
        elif k == 1:
            x = draw(st.integers(1, hi))
        elif k == 2:
            x = draw(st.sampled_from(A))
        elif k == 3:
            x = draw(st.sampled_from(A)) + draw(st.integers(-2, 2))
        else:
            i = draw(st.integers(0, n - 2))
            x = (A[i] + A[i + 1]) // 2 + draw(st.integers(0, 1))
        x = min(max(x, 1), MAXV)
        X.append(x)
    return fmt(A, X)

def inputs():
    return _gen()
