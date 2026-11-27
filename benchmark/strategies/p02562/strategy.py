# MASK_UNREACHABLE
import hypothesis.strategies as st

MAXV = 10**9


def _fmt(n, k, a):
    lines = [f"{n} {k}"]
    for row in a:
        lines.append(" ".join(map(str, row)))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 1\n5 3 2\n1 4 8\n7 6 9\n",
    "3 2\n10 10 1\n10 10 1\n1 1 10\n",
    "1 1\n0\n",
    "1 1\n1000000000\n",
    _fmt(5, 5, [[MAXV] * 5 for _ in range(5)]),
    _fmt(8, 3, [[0] * 8 for _ in range(8)]),
    _fmt(12, 6, [[(i * 37 + j * 91) % 1000003 * 997 for j in range(12)] for i in range(12)]),
    _fmt(10, 1, [[(i * j) % 7 for j in range(10)] for i in range(10)]),
    _fmt(14, 14, [[MAXV - (i + j) for j in range(14)] for i in range(14)]),
]


@st.composite
def _grid(draw):
    n = draw(st.integers(min_value=1, max_value=14))
    k = draw(st.one_of(st.just(1), st.just(n), st.integers(min_value=1, max_value=n)))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        val = st.integers(min_value=0, max_value=MAXV)
    elif mode == 1:
        val = st.integers(min_value=0, max_value=5)
    elif mode == 2:
        val = st.sampled_from([0, 1, MAXV - 1, MAXV])
    else:
        val = st.one_of(st.integers(min_value=0, max_value=MAXV),
                        st.sampled_from([0, MAXV]),
                        st.integers(min_value=0, max_value=20))
    a = [[draw(val) for _ in range(n)] for _ in range(n)]
    return _fmt(n, k, a)


def inputs():
    return _grid()
