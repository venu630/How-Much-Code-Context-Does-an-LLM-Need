import hypothesis.strategies as st

EXAMPLES = [
    "2\n1 5\n3 3\n",
    "3\n6 5\n-1 10\n3 3\n",
    "4\n7 10\n-10 3\n4 3\n-4 3\n",
    "20\n-8 1\n26 4\n0 5\n9 1\n19 4\n22 20\n28 27\n11 8\n-3 20\n-25 17\n10 4\n-18 27\n24 28\n-11 19\n2 27\n-2 18\n-1 12\n-24 29\n31 29\n29 7\n",
    "1\n0 1\n",
    "1\n-1000000000 1000000000\n",
    "2\n-1000000000 1000000000\n1000000000 1000000000\n",
    "5\n1 2\n2 2\n3 2\n4 2\n5 2\n",
    "5\n5 1\n4 1\n3 1\n2 1\n1 1\n",
    "6\n10 1\n0 100\n20 3\n21 1\n-5 4\n30 1000000000\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["small", "medium", "large", "consecutive"]))
    if mode == "consecutive":
        start = draw(st.integers(min_value=-1000, max_value=1000))
        xs = list(range(start, start + n))
        perm = draw(st.permutations(xs))
        xs = list(perm)
        dmax = 5
    else:
        if mode == "small":
            span = max(n * 2, 10)
            dmax = 10
        elif mode == "medium":
            span = n * 50 + 100
            dmax = 500
        else:
            span = 10**9
            dmax = 10**9
        lo = -min(span, 10**9)
        hi = min(span, 10**9)
        xs = draw(st.lists(st.integers(min_value=lo, max_value=hi),
                           min_size=n, max_size=n, unique=True))
    ds = draw(st.lists(st.integers(min_value=1, max_value=dmax),
                       min_size=n, max_size=n))
    lines = [str(n)] + [f"{x} {d}" for x, d in zip(xs, ds)]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
