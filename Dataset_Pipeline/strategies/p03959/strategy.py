import hypothesis.strategies as st

EXAMPLES = [
    "5\n1 3 3 3 3\n3 3 2 2 2\n",
    "5\n1 1 1 2 2\n3 2 1 1 1\n",
    "10\n1 3776 3776 8848 8848 8848 8848 8848 8848 8848\n8848 8848 8848 8848 8848 8848 8848 8848 3776 5\n",
    "1\n17\n17\n",
    "2\n1 5\n5 3\n",
    "2\n5 5\n5 5\n",
    "3\n1 1 2\n2 1 1\n",
    "4\n1000000000 1000000000 1000000000 1000000000\n1000000000 1000000000 1000000000 1000000000\n",
    "6\n2 2 5 5 7 7\n7 7 7 4 4 1\n",
    "3\n2 3 4\n4 4 4\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(2, 30), st.integers(2, 200)))
    small = draw(st.booleans())
    maxv = draw(st.integers(1, 10)) if small else draw(st.sampled_from([100, 10**4, 10**9]))
    vals = st.integers(1, maxv)
    T = sorted(draw(st.lists(vals, min_size=n, max_size=n)))
    A = sorted(draw(st.lists(vals, min_size=n, max_size=n)), reverse=True)
    mode = draw(st.integers(0, 4))
    if mode <= 2:
        # consistent overall maximum
        M = max(max(T), max(A))
        T[-1] = M
        A[0] = M
    elif mode == 3 and n >= 2:
        # Takahashi's record jumps at the last mountain to a value != Aoki's last
        M = max(max(T), max(A))
        T[-1] = M
        A[0] = M
        if A[-1] == M and M > 1:
            A[-1] = M - 1
            A = sorted(A, reverse=True)
            A[0] = M
        if T[-2] == M and M > 1:
            T[-2] = M - 1
            T = sorted(T)
            T[-1] = M
    return "%d\n%s\n%s\n" % (n, " ".join(map(str, T)), " ".join(map(str, A)))


def inputs():
    return _gen()
