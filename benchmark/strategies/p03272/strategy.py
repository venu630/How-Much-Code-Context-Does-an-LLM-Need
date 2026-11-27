from hypothesis import strategies as st

EXAMPLES = [
    "5 3\n-30 -10 10 20 50\n",
    "3 2\n10 20 30\n",
    "1 1\n0\n",
    "8 5\n-9 -6 -3 0 1 2 4 7\n",
    "4 2\n-100000000 -1 1 100000000\n",
    "2 2\n-5 5\n",
    "3 1\n-3 0 3\n",
    "6 6\n-3 -2 -1 1 2 3\n",
    "4 3\n-40 -30 -20 -10\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 200), st.integers(2, 12)))
    mode = draw(st.integers(0, 4))
    lim = draw(st.sampled_from([10, 1000, 10**8]))
    lim = max(lim, n + 2)
    if mode <= 2 and n >= 2:
        # both negatives and positives, optionally zero
        neg_cnt = draw(st.integers(1, n - 1))
        zero = draw(st.booleans()) and n - neg_cnt >= 2
        pos_cnt = n - neg_cnt - (1 if zero else 0)
        negs = draw(st.lists(st.integers(1, lim), min_size=neg_cnt, max_size=neg_cnt, unique=True))
        poss = draw(st.lists(st.integers(1, lim), min_size=pos_cnt, max_size=pos_cnt, unique=True))
        xs = [-v for v in negs] + poss + ([0] if zero else [])
    else:
        xs = draw(st.lists(st.integers(-lim, lim), min_size=n, max_size=n, unique=True))
    xs.sort()
    if mode <= 2 and n >= 2:
        k = draw(st.one_of(st.integers(2, n), st.integers(1, n)))
    else:
        k = draw(st.integers(1, n))
    return f"{n} {k}\n" + " ".join(map(str, xs)) + "\n"


def inputs():
    return _gen()
