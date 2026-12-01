import hypothesis.strategies as st

EXAMPLES = [
    "3\n7 12 8\n",
    "2\n11 11\n",
    "1\n0\n",
    "1\n12\n",
    "1\n6\n",
    "11\n1 2 3 4 5 6 7 8 9 10 11\n",
    "14\n12 12 0 5 5 5 3 9 1 11 6 6 2 10\n",
    "2\n12 12\n",
    "4\n4 4 8 12\n",
    "13\n0 1 2 3 4 5 6 7 8 9 10 11 12\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=14))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        vals = draw(st.lists(st.integers(0, 12), min_size=n, max_size=n))
    elif mode == 1:
        # distinct-ish values in 1..11, more likely to yield nonzero answer
        pool = draw(st.permutations(list(range(1, 12))))
        n = min(n, 11)
        vals = list(pool[:n])
    elif mode == 2:
        # few distinct values, many duplicates
        base = draw(st.lists(st.integers(0, 12), min_size=1, max_size=3))
        vals = draw(st.lists(st.sampled_from(base), min_size=n, max_size=n))
    else:
        # boundary-heavy values
        vals = draw(st.lists(st.sampled_from([0, 1, 6, 11, 12]), min_size=n, max_size=n))
    return "%d\n%s\n" % (len(vals), " ".join(map(str, vals)))


def inputs():
    return _gen()
