from hypothesis import strategies as st

EXAMPLES = [
    "3\n2 5\n6 1\n3 7\n",
    "4\n3 7\n2 9\n8 16\n10 8\n",
    "1\n1 1\n",
    "1\n1000000000 1000000000\n",
    "2\n1 1\n2 2\n",
    "2\n1 2\n2 1\n",
    "5\n1 1\n2 2\n3 3\n4 4\n5 5\n",
    "5\n1 5\n2 4\n3 3\n4 2\n5 1\n",
    "6\n10 3\n20 1\n30 2\n40 6\n50 4\n60 5\n",
    "4\n1000000000 1\n999999999 1000000000\n1 999999998\n2 999999999\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 8), st.integers(1, 40), st.integers(1, 200)))
    hi = draw(st.sampled_from([n, 2 * n, 10 * n + 10, 10**9]))
    hi = max(hi, n)
    xs = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n, unique=True))
    vs = draw(st.lists(st.integers(1, hi), min_size=n, max_size=n, unique=True))
    mode = draw(st.sampled_from(["rand", "sorted", "rev", "near"]))
    xs_sorted = sorted(xs)
    if mode == "sorted":
        vs = sorted(vs)
    elif mode == "rev":
        vs = sorted(vs, reverse=True)
    elif mode == "near":
        vs = sorted(vs)
        k = draw(st.integers(0, max(0, n // 3)))
        for _ in range(k):
            i = draw(st.integers(0, n - 1))
            j = draw(st.integers(max(0, i - 3), min(n - 1, i + 3)))
            vs[i], vs[j] = vs[j], vs[i]
    pairs = list(zip(xs_sorted, vs))
    perm = draw(st.permutations(list(range(n))))
    pairs = [pairs[p] for p in perm]
    lines = [str(n)] + ["%d %d" % (x, v) for x, v in pairs]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
