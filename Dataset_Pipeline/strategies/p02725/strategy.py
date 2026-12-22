import hypothesis.strategies as st


def _fmt(K, A):
    return f"{K} {len(A)}\n" + " ".join(map(str, A)) + "\n"


EXAMPLES = [
    "20 3\n5 10 15\n",
    "20 3\n0 5 15\n",
    "2 2\n0 1\n",
    "1000000 2\n0 999999\n",
    "1000000 2\n499999 500000\n",
    _fmt(200, list(range(200))),
    _fmt(1000000, [i * 5000 for i in range(200)]),
    _fmt(1000000, [0, 1, 2, 999998, 999999]),
    "10 4\n1 3 4 9\n",
    _fmt(150, list(range(0, 150, 3))),
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        K = draw(st.integers(2, 30))
    elif mode == 1:
        K = draw(st.integers(2, 1000))
    else:
        K = draw(st.integers(2, 10**6))
    maxN = min(K, 200)
    N = draw(st.integers(2, maxN))
    if N * 2 > K:
        # dense: pick which ones to exclude
        excl = draw(st.sets(st.integers(0, K - 1), min_size=K - N, max_size=K - N))
        A = [x for x in range(K) if x not in excl]
    else:
        if mode == 3:
            # clustered values near endpoints to make wrap-around interesting
            vals = st.one_of(
                st.integers(0, min(K - 1, 300)),
                st.integers(max(0, K - 301), K - 1),
                st.integers(0, K - 1),
            )
            s = draw(st.sets(vals, min_size=N, max_size=N))
        else:
            s = draw(st.sets(st.integers(0, K - 1), min_size=N, max_size=N))
        A = sorted(s)
    return _fmt(K, A)


def inputs():
    return _gen()
