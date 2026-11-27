from hypothesis import strategies as st


def _fmt(a):
    return str(len(a)) + "\n" + "".join(str(x) + "\n" for x in a)


EXAMPLES = [
    "3\n3\n1\n2\n",
    "4\n3\n4\n1\n2\n",
    "5\n3\n3\n4\n2\n4\n",
    "2\n2\n1\n",
    "2\n1\n2\n",
    "2\n1\n1\n",
    _fmt([i + 2 if i + 2 <= 200 else 2 for i in range(200)][:1] + [1] + list(range(4, 201)) + [2]),
    _fmt([3] + [2] * 2 + [3] * 197),
]


@st.composite
def _random_case(draw):
    n = draw(st.integers(2, 200))
    a = draw(st.lists(st.integers(1, n), min_size=n, max_size=n))
    return _fmt(a)


@st.composite
def _path_case(draw):
    # Build a path from 1 to 2 through distinct nodes, optionally broken into a cycle.
    n = draw(st.integers(2, 200))
    others = list(range(3, n + 1))
    perm = draw(st.permutations(others))
    k = draw(st.integers(0, len(perm)))
    path = [1] + list(perm[:k])
    a = [0] * (n + 1)
    for i in range(len(path) - 1):
        a[path[i]] = path[i + 1]
    reach = draw(st.booleans())
    if reach:
        a[path[-1]] = 2
    else:
        # point back into the path to create a cycle avoiding 2
        a[path[-1]] = draw(st.sampled_from(path))
    for v in range(1, n + 1):
        if v not in path:
            a[v] = draw(st.integers(1, n))
    return _fmt(a[1:])


def inputs():
    return st.one_of(_random_case(), _path_case())
