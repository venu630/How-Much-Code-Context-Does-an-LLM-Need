# MASK_UNREACHABLE
import hypothesis.strategies as st

LIM = 200000

EXAMPLES = [
    "4 5\n0 5\n-2 4\n3 4\n4 -4\n",
    "12 3\n1 1\n1 1\n1 1\n1 1\n1 2\n1 3\n2 1\n2 2\n2 3\n3 1\n3 2\n3 3\n",
    "1 0\n0 0\n",
    "1 0\n1 0\n",
    "2 200000\n200000 0\n-200000 -200000\n",
    "3 200000\n200000 200000\n-200000 200000\n0 -200000\n",
    "3 5\n3 4\n-3 -4\n4 3\n",
    "1 1\n0 -1\n",
]


def _point_strategy(D):
    small = st.integers(min_value=-min(LIM, D + 2), max_value=min(LIM, D + 2))
    full = st.integers(min_value=-LIM, max_value=LIM)
    tiny = st.integers(min_value=-5, max_value=5)
    coord = st.one_of(small, full, tiny)
    on_axis = st.tuples(st.sampled_from([D, -D]), st.just(0))
    on_axis2 = st.tuples(st.just(0), st.sampled_from([D, -D]))
    return st.one_of(st.tuples(coord, coord), on_axis, on_axis2)


@st.composite
def _gen(draw):
    D = draw(st.one_of(
        st.integers(min_value=0, max_value=10),
        st.integers(min_value=0, max_value=LIM),
        st.sampled_from([0, 1, 5, 25, 100000, LIM]),
    ))
    n = draw(st.integers(min_value=1, max_value=200))
    pts = draw(st.lists(_point_strategy(D), min_size=n, max_size=n))
    if D > 0 and draw(st.booleans()):
        for (a, b, c) in [(3, 4, 5), (5, 12, 13), (8, 15, 17)]:
            if D % c == 0:
                k = D // c
                pts[0] = (a * k * draw(st.sampled_from([1, -1])),
                          b * k * draw(st.sampled_from([1, -1])))
                break
    lines = ["%d %d" % (len(pts), D)] + ["%d %d" % p for p in pts]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
