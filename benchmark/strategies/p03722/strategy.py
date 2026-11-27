# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 3\n1 2 4\n2 3 3\n1 3 5\n",
    "2 2\n1 2 1\n2 1 1\n",
    "6 5\n1 2 -1000000000\n2 3 -1000000000\n3 4 -1000000000\n4 5 -1000000000\n5 6 -1000000000\n",
    "2 1\n1 2 -1000000000\n",
    "2 1\n1 2 1000000000\n",
    "4 4\n1 4 5\n2 3 1\n3 2 1\n1 2 -3\n",
    "4 5\n1 2 1\n2 4 1\n1 3 1\n3 1 1\n4 3 -10\n",
    "5 6\n1 2 3\n2 3 -1\n3 2 -1\n3 5 2\n1 4 7\n4 5 -2\n",
    "5 7\n1 2 1000000000\n2 3 1000000000\n3 4 1000000000\n4 5 1000000000\n5 1 -1000000000\n2 4 0\n3 1 -1000000000\n",
]

weight = st.one_of(
    st.integers(-10, 10),
    st.sampled_from([-10**9, 10**9, 0]),
    st.integers(-10**9, 10**9),
)


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 40))
    maxm = min(n * (n - 1), 200)
    inter = list(range(2, n))
    mids = draw(st.lists(st.sampled_from(inter), unique=True, max_size=min(len(inter), 15))) if inter else []
    path = [1] + mids + [n]
    edges = set()
    order = []
    for i in range(len(path) - 1):
        e = (path[i], path[i + 1])
        if e not in edges:
            edges.add(e)
            order.append(e)
    extra_target = draw(st.integers(0, maxm - len(order)))
    extras = draw(st.lists(
        st.tuples(st.integers(1, n), st.integers(1, n)).filter(lambda t: t[0] != t[1]),
        max_size=extra_target))
    for e in extras:
        if e not in edges and len(order) < maxm:
            edges.add(e)
            order.append(e)
    perm = draw(st.permutations(order))
    lines = ["%d %d" % (n, len(perm))]
    for a, b in perm:
        lines.append("%d %d %d" % (a, b, draw(weight)))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
