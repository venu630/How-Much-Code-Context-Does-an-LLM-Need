from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n100 50 200\n",
    "5 8\n50 30 40 10 20\n",
    "10 100\n7 10 4 5 9 3 6 8 2 1\n",
    "2 2\n1 2\n",
    "2 1000000000\n1 1000000000\n",
    "6 2\n10 20 5 15 1 11\n",
    "8 7\n40 50 30 40 20 31 10 21\n".replace("30 40", "30 41").replace("40 50 30 41", "40 50 30 39"),
    "5 3\n5 4 3 2 6\n",
    "7 5\n100 1 101 2 102 3 103\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    t = draw(st.one_of(st.integers(min_value=2, max_value=10),
                       st.integers(min_value=2, max_value=10**9)))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        hi = min(10**9, max(n, draw(st.integers(min_value=n, max_value=3 * n))))
        vals = draw(st.lists(st.integers(min_value=1, max_value=hi),
                             min_size=n, max_size=n, unique=True))
    elif mode == 1:
        vals = draw(st.lists(st.integers(min_value=1, max_value=10**9),
                             min_size=n, max_size=n, unique=True))
    elif mode == 2:
        # pattern of pairs (low, low+d) with decreasing lows -> many max-diff pairs
        k = n // 2
        d = draw(st.integers(min_value=1, max_value=1000))
        base = 10**6
        step = d + draw(st.integers(min_value=1, max_value=50))
        vals = []
        for i in range(k):
            low = base - i * step
            vals.append(low)
            vals.append(low + d)
        if n % 2 == 1:
            vals.append(1)
        # ensure distinctness (should hold since step > d)
        seen = set()
        out = []
        for v in vals:
            while v in seen:
                v += 2 * 10**6
            seen.add(v)
            out.append(v)
        vals = out
    else:
        perm = draw(st.permutations(list(range(1, n + 1))))
        vals = list(perm)
    # ensure profit >= 1: some ascending pair exists
    if all(vals[i] > vals[i + 1] for i in range(len(vals) - 1)):
        vals[0], vals[1] = vals[1], vals[0]
    return "%d %d\n%s\n" % (len(vals), t, " ".join(map(str, vals)))


def inputs():
    return _gen()
