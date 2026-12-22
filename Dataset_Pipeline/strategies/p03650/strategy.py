import hypothesis.strategies as st


def _fmt(p):
    return f"{len(p)}\n{' '.join(map(str, p))}\n"


EXAMPLES = [
    "4\n2 3 4 1\n",
    "3\n2 3 1\n",
    "4\n2 3 1 1\n",
    "6\n4 5 6 5 6 4\n",
    "2\n2 1\n",
    _fmt([2, 1] + [i - 1 for i in range(3, 201)]),
    _fmt([199] + list(range(1, 199)) + [1]),
    _fmt([2, 3, 1] + [1] * 197),
    _fmt([200] + list(range(1, 200))),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(2, 200)))
    k = draw(st.one_of(st.integers(2, n), st.just(2), st.just(min(3, n)), st.just(n)))
    parent = [0] * n
    for i in range(k):
        parent[i] = (i - 1) % k
    mode = draw(st.sampled_from(["rand", "chain", "star"]))
    for i in range(k, n):
        if mode == "chain":
            parent[i] = draw(st.sampled_from([i - 1, max(0, i - 2)]))
        elif mode == "star":
            parent[i] = draw(st.integers(0, min(i - 1, k - 1)))
        else:
            parent[i] = draw(st.integers(0, i - 1))
    perm = draw(st.permutations(list(range(n))))
    p = [0] * n
    for i in range(n):
        p[perm[i]] = perm[parent[i]] + 1
    return _fmt(p)


def inputs():
    return _gen()
