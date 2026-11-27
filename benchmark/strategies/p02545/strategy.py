import hypothesis.strategies as st


def _apply_ops(a, ops):
    a = list(a)
    for x, side in ops:
        pos = [i for i, v in enumerate(a) if v == x]
        del a[pos[1]]
        if side == 0:
            a.insert(0, x)
        else:
            a.append(x)
    return a


def _fmt(n, a, b):
    return "%d\n%s\n%s\n" % (n, " ".join(map(str, a)), " ".join(map(str, b)))


_A33 = [((i % 33) + 1) for i in range(99)]
_B33 = _apply_ops(_A33, [((i * 7) % 33 + 1, i % 2) for i in range(20)])

EXAMPLES = [
    "3\n2 3 1 1 3 2 2 1 3\n1 2 2 3 1 2 3 1 3\n",
    "3\n1 1 1 2 2 2 3 3 3\n1 1 1 2 2 2 3 3 3\n",
    "3\n2 3 3 1 1 1 2 2 3\n3 2 2 1 1 1 3 3 2\n",
    "8\n3 6 7 5 4 8 4 1 1 3 8 7 3 8 2 4 7 5 2 2 6 5 6 1\n7 5 8 1 3 6 7 5 4 8 1 3 3 8 2 4 2 6 5 6 1 4 7 2\n",
    "1\n1 1 1\n1 1 1\n",
    "2\n1 1 1 2 2 2\n2 1 1 2 2 1\n",
    "2\n1 2 1 2 1 2\n2 2 1 1 1 2\n",
    _fmt(33, _A33, _B33),
    _fmt(33, _A33, list(reversed(_A33))),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 6), st.integers(1, 15), st.integers(1, 33)))
    base = [v for v in range(1, n + 1) for _ in range(3)]
    a = draw(st.permutations(base))
    mode = draw(st.sampled_from(["ops", "ops", "ops", "ops", "random", "same"]))
    if mode == "same":
        b = list(a)
    elif mode == "random":
        b = draw(st.permutations(base))
    else:
        k = draw(st.integers(0, 2 * n + 2))
        ops = draw(st.lists(st.tuples(st.integers(1, n), st.integers(0, 1)),
                            min_size=k, max_size=k))
        b = _apply_ops(a, ops)
        if draw(st.integers(0, 9)) == 0:
            # occasionally perturb with a random swap to create infeasible-ish cases
            i = draw(st.integers(0, 3 * n - 1))
            j = draw(st.integers(0, 3 * n - 1))
            b[i], b[j] = b[j], b[i]
    return _fmt(n, a, b)


def inputs():
    return _gen()
