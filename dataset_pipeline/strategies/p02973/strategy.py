# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(a):
    return str(len(a)) + "\n" + "".join(str(x) + "\n" for x in a)


EXAMPLES = [
    "5\n2\n1\n4\n5\n3\n",
    "4\n0\n0\n0\n0\n",
    "1\n0\n",
    "1\n1000000000\n",
    _fmt(list(range(1, 101))),
    _fmt(list(range(200, 0, -1))),
    _fmt([1000000000] * 200),
    _fmt([0, 1000000000, 0, 1000000000, 5, 5, 3, 7, 2, 9]),
    _fmt([(i * 37) % 11 for i in range(150)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        vals = st.integers(min_value=0, max_value=3)
    elif mode == 1:
        vals = st.integers(min_value=0, max_value=20)
    elif mode == 2:
        vals = st.integers(min_value=0, max_value=10**9)
    else:
        vals = st.sampled_from([0, 1, 10**9 - 1, 10**9])
    a = draw(st.lists(vals, min_size=n, max_size=n))
    shape = draw(st.integers(min_value=0, max_value=5))
    if shape == 0:
        a.sort()
    elif shape == 1:
        a.sort(reverse=True)
    elif shape == 2:
        a.sort()
        a = a[::2] + a[1::2][::-1]
    return _fmt(a)


def inputs():
    return _gen()
