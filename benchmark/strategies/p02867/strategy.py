import hypothesis.strategies as st

EXAMPLES = [
    "3\n1 3 2\n1 2 3\n",
    "3\n1 2 3\n2 2 2\n",
    "6\n3 1 2 6 3 4\n2 2 8 3 4 3\n",
    "2\n1 1\n1 1\n",
    "2\n2 1\n1 2\n",
    "2\n1000000000 1\n1 1000000000\n",
    "4\n4 1 2 3\n1 2 3 4\n",
    "5\n5 5 5 5 5\n5 5 5 5 5\n",
    "5\n2 3 4 5 1\n1 2 3 4 5\n",
    "4\n1 2 3 4\n10 10 10 10\n",
]


def _fmt(n, a, b):
    return "%d\n%s\n%s\n" % (n, " ".join(map(str, a)), " ".join(map(str, b)))


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 6), st.integers(2, 30), st.integers(2, 200)))
    hi = draw(st.sampled_from([2, 3, 5, 10, 100, 10**9]))
    vals = st.integers(1, hi)
    mode = draw(st.integers(0, 4))
    if mode == 0:
        # fully random
        a = draw(st.lists(vals, min_size=n, max_size=n))
        b = draw(st.lists(vals, min_size=n, max_size=n))
    elif mode == 1:
        # A is a permutation of B (cyclic structure matters)
        b = draw(st.lists(vals, min_size=n, max_size=n))
        a = list(draw(st.permutations(b)))
    elif mode == 2:
        # sorted A <= sorted B, then shuffled
        b = draw(st.lists(vals, min_size=n, max_size=n))
        a = [draw(st.integers(1, x)) for x in b]
        a = list(draw(st.permutations(a)))
    elif mode == 3:
        # single cycle: B sorted distinct-ish, A rotated
        b = sorted(draw(st.lists(vals, min_size=n, max_size=n)))
        k = draw(st.integers(1, n - 1))
        a = b[k:] + b[:k]
        if draw(st.booleans()):
            perm = list(draw(st.permutations(list(range(n)))))
            a = [a[p] for p in perm]
            b = [b[p] for p in perm]
    else:
        # mostly-equal values with a few changes
        base = draw(vals)
        a = [base] * n
        b = [base] * n
        cnt = draw(st.integers(0, min(n, 5)))
        for _ in range(cnt):
            i = draw(st.integers(0, n - 1))
            a[i] = draw(vals)
            j = draw(st.integers(0, n - 1))
            b[j] = draw(vals)
    return _fmt(n, a, b)


def inputs():
    return _gen()
