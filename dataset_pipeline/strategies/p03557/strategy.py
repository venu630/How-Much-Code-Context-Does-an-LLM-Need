# MASK_UNREACHABLE
from hypothesis import strategies as st

def _fmt(n, a, b, c):
    return "%d\n%s\n%s\n%s\n" % (n, " ".join(map(str, a)), " ".join(map(str, b)), " ".join(map(str, c)))

EXAMPLES = [
    "2\n1 5\n2 4\n3 6\n",
    "3\n1 1 1\n2 2 2\n3 3 3\n",
    "6\n3 14 159 2 6 53\n58 9 79 323 84 6\n2643 383 2 79 50 288\n",
    "2\n1 1\n1 1\n1 1\n",
    "2\n1000000000 1000000000\n1000000000 1000000000\n1000000000 1000000000\n",
    "2\n5 5\n3 3\n1 1\n",
    _fmt(200, [1] * 200, [2] * 200, [3] * 200),
    _fmt(200, list(range(1, 201)), list(range(201, 1, -1)), list(range(1000000000, 999999800, -1))),
    _fmt(150, [i % 7 + 1 for i in range(150)], [i % 5 + 2 for i in range(150)], [i % 9 + 1 for i in range(150)]),
]

@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    hi = draw(st.sampled_from([3, 10, 100, 10**9]))
    v = st.integers(min_value=1, max_value=hi)
    a = draw(st.lists(v, min_size=n, max_size=n))
    b = draw(st.lists(v, min_size=n, max_size=n))
    c = draw(st.lists(v, min_size=n, max_size=n))
    return _fmt(n, a, b, c)

def inputs():
    return _gen()
