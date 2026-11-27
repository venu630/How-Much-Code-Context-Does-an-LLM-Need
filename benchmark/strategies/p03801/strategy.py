# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(a):
    return "%d\n%s\n" % (len(a), " ".join(map(str, a)))


EXAMPLES = [
    "2\n1 2\n",
    "10\n1 2 1 3 2 4 2 5 8 1\n",
    "1\n1\n",
    "1\n1000000000\n",
    "5\n5 5 5 5 5\n",
    "6\n1 2 3 4 5 6\n",
    "6\n6 5 4 3 2 1\n",
    "4\n1000000000 1 1000000000 999999999\n",
    _fmt([1000000000] * 200),
    _fmt([(i * 7919) % 1000000000 + 1 for i in range(200)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=4))
    if mode == 0:
        vals = st.integers(min_value=1, max_value=5)
    elif mode == 1:
        vals = st.integers(min_value=1, max_value=50)
    elif mode == 2:
        vals = st.integers(min_value=1, max_value=10**9)
    elif mode == 3:
        vals = st.integers(min_value=10**9 - 10, max_value=10**9)
    else:
        vals = st.one_of(st.integers(min_value=1, max_value=3),
                         st.integers(min_value=10**9 - 3, max_value=10**9),
                         st.integers(min_value=1, max_value=10**9))
    a = draw(st.lists(vals, min_size=n, max_size=n))
    order = draw(st.integers(min_value=0, max_value=3))
    if order == 1:
        a.sort()
    elif order == 2:
        a.sort(reverse=True)
    return _fmt(a)


def inputs():
    return _gen()
