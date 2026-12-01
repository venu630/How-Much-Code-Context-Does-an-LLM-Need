from hypothesis import strategies as st

EXAMPLES = [
    "3\n2 4 6\n",
    "8\n1 2 3 4 6 8 12 12\n",
    "1\n5\n",
    "2\n7 7\n",
    "2\n64 128\n",
    "5\n1 1 1 1 1\n",
    "2\n30030 60060\n",
    "6\n12 18 30 60 210 210\n",
    "4\n2 3 5 7\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 4))
    n = draw(st.integers(1, 40))
    if mode == 0:
        # plain small random values
        vals = draw(st.lists(st.integers(1, 300), min_size=n, max_size=n))
    elif mode == 1:
        # multiples of a common base -> many shared divisors (hits region)
        base = draw(st.sampled_from([2, 4, 6, 8, 12, 30, 60]))
        hi = max(1, 300 // base)
        ks = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n))
        vals = [base * k for k in ks]
    elif mode == 2:
        # repeated values
        n = max(n, 2)
        pool = draw(st.lists(st.integers(1, 300), min_size=1, max_size=4))
        vals = draw(st.lists(st.sampled_from(pool), min_size=n, max_size=n))
    elif mode == 3:
        # prime powers / highly composite numbers
        pool = [2, 4, 8, 16, 32, 64, 128, 256, 3, 9, 27, 81, 243, 6, 12, 24, 36, 48,
                60, 72, 120, 180, 240, 210, 5, 25, 125, 7, 49, 1]
        vals = draw(st.lists(st.sampled_from(pool), min_size=n, max_size=n))
    else:
        # mixture of composite values with small numbers
        n = max(n, 2)
        vals = draw(st.lists(st.integers(1, 60).map(lambda v: v * 2),
                             min_size=n, max_size=n))
        vals = [min(v, 300) for v in vals]
    return "%d\n%s\n" % (len(vals), " ".join(map(str, vals)))


def inputs():
    return _gen()
