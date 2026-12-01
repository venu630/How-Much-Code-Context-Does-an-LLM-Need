from hypothesis import strategies as st

MAXV = 10**9


def _simulate(K, A, B):
    """Mirror reference loop. Returns ('ok',), ('eq',), or ('crash', consumed_after_last_B)."""
    ca = []
    s = 0
    for x in A:
        s += x
        ca.append(s)
    cb = []
    s = 0
    for x in B:
        s += x
        cb.append(s)
    i = j = 0
    c = K
    consumed = 0
    n, m = len(ca), len(cb)
    steps = 0
    while i < n or j < m:
        steps += 1
        if steps > 10**6:
            return ('eq',)
        if i == n:
            if c < B[j]:
                return ('ok',)
            c -= B[j]
            consumed += B[j]
            j += 1
            continue
        if j == m:
            return ('crash', consumed)
        if cb[j] < ca[i]:
            if c < B[j]:
                return ('ok',)
            c -= B[j]
            consumed += B[j]
            j += 1
        elif ca[i] < cb[j]:
            if c < A[i]:
                return ('ok',)
            c -= A[i]
            consumed += A[i]
            i += 1
        else:
            return ('eq',)
    return ('ok',)


def _fmt(K, A, B):
    return "%d %d %d\n%s\n%s\n" % (len(A), len(B), K,
                                   " ".join(map(str, A)), " ".join(map(str, B)))


EXAMPLES = [
    "3 4 240\n60 90 120\n80 150 80 150\n",
    "3 4 730\n60 90 120\n80 150 80 150\n",
    "1 1 5\n2\n3\n",
    "1 1 1\n2\n3\n",
    "2 1 3\n1 1\n5\n",
    "1 2 10\n4\n1 5\n",
    "3 3 1000000000\n1000000000 1000000000 1000000000\n999999999 1000000000 1000000000\n",
    _fmt(1000000000, [2] * 200, [3] + [2] * 199),
    _fmt(150, [2] * 200, [3] + [2] * 199),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    m = draw(st.integers(1, 200))
    mode = draw(st.sampled_from(["small", "big", "mixed"]))
    if mode == "small":
        hi = draw(st.integers(1, 30))
    elif mode == "big":
        hi = MAXV
    else:
        hi = draw(st.integers(1, 10**6))
    parity = draw(st.booleans())
    if parity:
        h2 = max(1, (hi - 1) // 2)
        h2 = min(h2, (MAXV - 1) // 2)
        A = [2 * draw(st.integers(1, h2)) for _ in range(n)]
        B = [2 * draw(st.integers(1, h2)) for _ in range(m)]
        B[0] = 2 * draw(st.integers(0, h2)) + 1
    else:
        A = [draw(st.integers(1, hi)) for _ in range(n)]
        B = [draw(st.integers(1, hi)) for _ in range(m)]
    if draw(st.booleans()) and sum(B) <= sum(A):
        A, B = B, A
    total = sum(A) + sum(B)
    kmode = draw(st.sampled_from(["any", "frac", "all", "tiny"]))
    if kmode == "any":
        K = draw(st.integers(1, MAXV))
    elif kmode == "frac":
        K = draw(st.integers(1, max(1, min(MAXV, total))))
    elif kmode == "all":
        K = min(MAXV, total + draw(st.integers(0, 5)))
    else:
        K = draw(st.integers(1, 5))
    r = _simulate(K, A, B)
    if r[0] == 'crash':
        K2 = r[1] - 1
        st_ok = K2 >= 1
        from hypothesis import assume
        assume(st_ok)
        K = K2
        r = _simulate(K, A, B)
    from hypothesis import assume
    assume(r[0] == 'ok')
    return _fmt(K, A, B)


def inputs():
    return _gen()
