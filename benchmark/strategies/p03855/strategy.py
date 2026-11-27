# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, roads, rails):
    lines = ["%d %d %d" % (n, len(roads), len(rails))]
    lines += ["%d %d" % e for e in roads]
    lines += ["%d %d" % e for e in rails]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "4 3 1\n1 2\n2 3\n3 4\n2 3\n",
    "4 2 2\n1 2\n2 3\n1 4\n2 3\n",
    "7 4 4\n1 2\n2 3\n2 5\n6 7\n3 5\n4 5\n3 4\n6 7\n",
    "2 1 1\n1 2\n1 2\n",
    "3 3 3\n1 2\n1 3\n2 3\n1 2\n1 3\n2 3\n",
    "5 1 1\n1 2\n4 5\n",
    _fmt(200, [(i, i + 1) for i in range(1, 101)], [(i, i + 2) for i in range(1, 101)]),
    _fmt(150, [(1, i) for i in range(2, 102)], [(i, 150) for i in range(50, 150)]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 8), st.integers(2, 40), st.integers(2, 200)))
    pairs = [(p, q) for p in range(1, n + 1) for q in range(p + 1, n + 1)]
    cap = min(100, len(pairs))
    roads = draw(st.lists(st.sampled_from(pairs), min_size=1, max_size=cap, unique=True))
    rails = draw(st.lists(st.sampled_from(pairs), min_size=1, max_size=cap, unique=True))
    return _fmt(n, roads, rails)


def inputs():
    return _gen()
