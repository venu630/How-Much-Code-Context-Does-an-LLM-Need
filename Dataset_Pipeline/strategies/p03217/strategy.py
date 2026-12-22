# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(d, pts):
    lines = ["%d %d" % (len(pts), d)]
    for x, y in pts:
        lines.append("%d %d" % (x, y))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 1\n0 0\n1 0\n2 0\n",
    "19 2\n1 3\n2 3\n0 1\n1 1\n2 1\n3 1\n4 4\n5 4\n6 4\n7 4\n8 4\n8 3\n8 2\n8 1\n8 0\n7 0\n6 0\n5 0\n4 0\n",
    "8 3\n0 0\n0 3\n3 0\n3 3\n2 2\n2 5\n5 2\n5 5\n",
    "2 1\n0 0\n1000000000 1000000000\n",
    "2 20\n0 0\n1000000000 999999999\n",
    _fmt(5, [(i * 5, j * 5) for i in range(10) for j in range(10)]),
    _fmt(7, [(i, j) for i in range(14) for j in range(14)]),
    "4 25\n0 0\n24 24\n25 25\n1000000000 0\n",
]


@st.composite
def _gen(draw):
    d = draw(st.integers(min_value=1, max_value=20))
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        hi = draw(st.integers(min_value=1, max_value=60))
        # ensure enough points available
        while (hi + 1) * (hi + 1) < n:
            hi += 1
        coord = st.integers(min_value=0, max_value=hi)
    elif mode == 1:
        coord = st.integers(min_value=0, max_value=10**9)
    else:
        coord = st.one_of(
            st.integers(min_value=0, max_value=10),
            st.integers(min_value=10**9 - 10, max_value=10**9),
            st.integers(min_value=0, max_value=10**9),
        )
    pts = draw(st.sets(st.tuples(coord, coord), min_size=2, max_size=n))
    pts = sorted(pts)
    pts = draw(st.permutations(pts))
    return _fmt(d, list(pts))


def inputs():
    return _gen()
