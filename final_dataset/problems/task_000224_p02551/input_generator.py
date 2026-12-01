import hypothesis.strategies as st

EXAMPLES = [
    "5 5\n1 3\n2 3\n1 4\n2 2\n1 2\n",
    "3 0\n",
    "3 2\n1 2\n2 2\n",
    "3 1\n2 2\n",
    "200000 0\n",
    "176527 15\n1 81279\n2 22308\n2 133061\n1 80744\n2 44603\n1 170938\n2 139754\n2 15220\n1 172794\n1 159290\n2 156968\n1 56426\n2 77429\n1 97459\n2 71282\n",
    "6 8\n1 2\n1 3\n1 4\n1 5\n2 2\n2 3\n2 4\n2 5\n",
    "6 8\n2 5\n1 5\n2 4\n1 4\n2 3\n1 3\n2 2\n1 2\n",
    "200000 4\n1 199999\n2 199999\n1 2\n2 2\n",
]


@st.composite
def _small(draw):
    n = draw(st.integers(min_value=3, max_value=100))
    allq = [(t, x) for t in (1, 2) for x in range(2, n)]
    perm = draw(st.permutations(allq))
    qmax = min(2 * n - 4, 200)
    q = draw(st.integers(min_value=min(1, qmax), max_value=qmax))
    qs = perm[:q]
    lines = ["%d %d" % (n, q)] + ["%d %d" % p for p in qs]
    return "\n".join(lines) + "\n"


@st.composite
def _large(draw):
    n = draw(st.integers(min_value=101, max_value=200000))
    qs = draw(
        st.lists(
            st.tuples(st.integers(1, 2), st.integers(2, n - 1)),
            min_size=0,
            max_size=150,
            unique=True,
        )
    )
    lines = ["%d %d" % (n, len(qs))] + ["%d %d" % p for p in qs]
    return "\n".join(lines) + "\n"


def inputs():
    return st.one_of(_small(), _small(), _large())
