import hypothesis.strategies as st

MAXV = (1 << 64) - 1


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 3), st.integers(2, 12), st.integers(2, 35)))
    S = draw(st.lists(st.integers(0, 1), min_size=n, max_size=n))
    T = draw(st.lists(st.integers(0, 1), min_size=n, max_size=n))
    # optionally force at least one OR row to favor the region
    if draw(st.booleans()) and 1 not in S:
        S[draw(st.integers(0, n - 1))] = 1
    # optionally make all T = 1 to hit the "no zero column" path
    tmode = draw(st.integers(0, 4))
    if tmode == 0:
        T = [1] * n
    elif tmode == 1:
        T = [0] * n

    nbits = draw(st.sampled_from([1, 3, 8, 64]))
    U = [0] * n
    V = [0] * n
    has_or_row = 1 in S
    for b in range(nbits):
        mode = draw(st.integers(0, 3))
        if mode >= 1 and has_or_row:
            # region-targeting bit:
            # rows with S=0 must have bit 0; at least one S=1 row has bit 0
            rb = [0] * n
            or_rows = [i for i in range(n) if S[i] == 1]
            zero_row = draw(st.sampled_from(or_rows))
            for i in or_rows:
                if i != zero_row:
                    rb[i] = draw(st.integers(0, 1))
            # columns: bit equals T (so ps ^ v == 0)
            cb = list(T)
        else:
            rb = draw(st.lists(st.integers(0, 1), min_size=n, max_size=n))
            cb = draw(st.lists(st.integers(0, 1), min_size=n, max_size=n))
        for i in range(n):
            U[i] |= rb[i] << b
            V[i] |= cb[i] << b
    # optionally shift bits to high positions
    if nbits < 64 and draw(st.booleans()):
        sh = draw(st.integers(0, 64 - nbits))
        U = [u << sh for u in U]
        V = [v << sh for v in V]
    lines = [
        str(n),
        " ".join(map(str, S)),
        " ".join(map(str, T)),
        " ".join(map(str, U)),
        " ".join(map(str, V)),
    ]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()


EXAMPLES = [
    "2\n0 1\n1 0\n1 1\n1 0\n",
    "2\n1 1\n1 0\n15 15\n15 11\n",
    "1\n0\n1\n5\n5\n",
    "2\n1 1\n0 0\n0 0\n0 0\n",
    "2\n1 0\n1 1\n0 0\n1 1\n",
    "3\n1 1 0\n0 1 0\n6 0 0\n0 7 0\n",
    "3\n1 1 1\n1 1 1\n%d %d %d\n%d %d %d\n" % (MAXV, MAXV, MAXV, MAXV, MAXV, MAXV),
    "4\n1 0 1 1\n1 1 1 1\n2 0 0 3\n3 3 3 3\n",
    "3\n0 0 0\n0 0 0\n%d 0 1\n0 %d 1\n" % (MAXV, MAXV),
]
