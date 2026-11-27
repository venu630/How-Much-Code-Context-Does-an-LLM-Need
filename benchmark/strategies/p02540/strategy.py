import hypothesis.strategies as st


def _fmt(xs, ys):
    n = len(xs)
    lines = [str(n)] + ["%d %d" % (xs[i], ys[i]) for i in range(n)]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "1\n1 1\n",
    "4\n1 4\n2 3\n3 1\n4 2\n",
    "7\n6 4\n4 3\n3 5\n7 1\n2 7\n5 2\n1 6\n",
    "2\n1 2\n2 1\n",
    "2\n1 1\n2 2\n",
    _fmt(list(range(1, 201)), list(range(200, 0, -1))),
    _fmt(list(range(1, 201)), list(range(1, 201))),
    _fmt(list(range(200, 0, -1)), [((i * 37) % 200) + 1 for i in range(200)]),
    "5\n1 3\n2 5\n3 1\n4 4\n5 2\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 8), st.integers(1, 200)))
    mode = draw(st.sampled_from(["rand", "rand", "anti", "blocks", "ident"]))
    xs = draw(st.permutations(list(range(1, n + 1))))
    if mode == "rand":
        ys_by_x = list(draw(st.permutations(list(range(1, n + 1)))))
    elif mode == "anti":
        ys_by_x = list(range(n, 0, -1))
        swaps = draw(st.lists(st.integers(0, max(0, n - 2)), max_size=5))
        for s in swaps:
            if s + 1 < n:
                ys_by_x[s], ys_by_x[s + 1] = ys_by_x[s + 1], ys_by_x[s]
    elif mode == "blocks":
        # anti-diagonal blocks, each internally shuffled
        ys_by_x = []
        remaining = n
        top = n
        while remaining > 0:
            sz = draw(st.integers(1, remaining))
            block = list(range(top - sz + 1, top + 1))
            block = list(draw(st.permutations(block)))
            ys_by_x.extend(block)
            top -= sz
            remaining -= sz
    else:
        ys_by_x = list(range(1, n + 1))
    # city order given by xs permutation; y determined by x
    ys = [ys_by_x[x - 1] for x in xs]
    return _fmt(list(xs), ys)


def inputs():
    return _gen()
