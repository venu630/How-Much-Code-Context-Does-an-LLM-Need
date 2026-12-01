import hypothesis.strategies as st

EXAMPLES = [
    "4\n1\n3\n2\n4\n",
    "6\n3\n2\n5\n1\n4\n6\n",
    "8\n6\n3\n1\n2\n7\n4\n8\n5\n",
    "1\n1\n",
    "2\n2\n1\n",
    "5\n1\n2\n3\n4\n5\n",
    "5\n5\n4\n3\n2\n1\n",
    "200\n" + "".join(f"{i}\n" for i in range(200, 0, -1)),
    "200\n" + "".join(f"{i}\n" for i in list(range(101, 201)) + list(range(1, 101))),
]


def _fmt(p):
    return f"{len(p)}\n" + "".join(f"{x}\n" for x in p)


@st.composite
def _perm(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))

    if mode == 0:
        # Uniformly shuffled permutation.
        p = draw(st.permutations(list(range(1, n + 1))))
    elif mode == 1:
        # Sorted, then a few random swaps.
        p = list(range(1, n + 1))
        k = draw(st.integers(min_value=0, max_value=5))
        for _ in range(k):
            i = draw(st.integers(min_value=0, max_value=n - 1))
            j = draw(st.integers(min_value=0, max_value=n - 1))
            p[i], p[j] = p[j], p[i]
    elif mode == 2:
        # Interleave consecutive-value blocks so that long increasing runs
        # of positions appear.
        cuts = draw(st.lists(st.integers(min_value=1, max_value=max(1, n - 1)),
                             max_size=6, unique=True))
        cuts = sorted(c for c in cuts if 0 < c < n)
        bounds = [0] + cuts + [n]
        blocks = [list(range(bounds[i] + 1, bounds[i + 1] + 1))
                  for i in range(len(bounds) - 1)]
        order = draw(st.permutations(list(range(len(blocks)))))
        p = []
        for b in order:
            p.extend(blocks[b])
    else:
        # Reverse order.
        p = list(range(n, 0, -1))

    return _fmt(list(p))


def inputs():
    return _perm()
