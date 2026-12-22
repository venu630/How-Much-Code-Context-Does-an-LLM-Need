import hypothesis.strategies as st


def _fmt(n, k, a):
    return "%d %d\n%s\n" % (n, k, " ".join(map(str, a)))


EXAMPLES = [
    "3 1\n2 3 1\n",
    "4 2\n1 1 2 2\n",
    "8 2\n4 1 2 3 1 2 3 4\n",
    "2 1\n2 1\n",
    "5 10\n3 1 2 3 4\n",
    _fmt(200, 1, [200] + [i - 1 for i in range(2, 201)]),
    _fmt(200, 3, [1] + [i - 1 for i in range(2, 201)]),
    _fmt(200, 1, [1] * 200),
    _fmt(150, 7, [75] + [(i // 2) for i in range(2, 151)]),
    _fmt(6, 4, [2, 1, 2, 3, 4, 5]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(3, 12), st.integers(2, 200)))
    order = draw(st.permutations(list(range(2, n + 1))))
    mode = draw(st.sampled_from(["random", "chain", "shallow", "deep"]))
    a = [0] * (n + 1)
    for j, v in enumerate(order):
        if mode == "chain":
            a[v] = 1 if j == 0 else order[j - 1]
        elif mode == "shallow":
            idx = draw(st.integers(0, min(j, 2)))
            a[v] = 1 if idx == 0 else order[idx - 1]
        elif mode == "deep":
            lo = max(0, j - 2)
            idx = draw(st.integers(lo, j))
            a[v] = 1 if idx == 0 else order[idx - 1]
        else:
            idx = draw(st.integers(0, j))
            a[v] = 1 if idx == 0 else order[idx - 1]
    a[1] = draw(st.one_of(st.just(1), st.integers(1, n)))
    if n >= 3:
        k = draw(st.one_of(
            st.integers(1, n - 2),
            st.integers(1, n - 2),
            st.integers(1, min(3, n - 2)),
            st.integers(1, 10 ** 9),
        ))
    else:
        k = draw(st.integers(1, 10 ** 9))
    return _fmt(n, k, a[1:])


def inputs():
    return _gen()
