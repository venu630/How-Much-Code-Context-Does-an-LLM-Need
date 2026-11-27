# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 20 30\n3 1 2\n",
    "4 20 30\n4 2 3 1\n",
    "1 10 10\n1\n",
    "4 1000000000 1000000000\n4 3 2 1\n",
    "9 40 50\n5 3 4 7 6 1 2 9 8\n",
    "2 1 1000000000\n2 1\n",
    "5 7 3\n1 2 3 4 5\n",
    "10 1000000000 1\n10 9 8 7 6 5 4 3 2 1\n",
    "8 5 5\n2 1 4 3 6 5 8 7\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 40)))
    big = st.integers(1, 10**9)
    small = st.integers(1, 100)
    a = draw(st.one_of(small, big, st.just(10**9), st.just(1)))
    b = draw(st.one_of(small, big, st.just(10**9), st.just(1)))
    kind = draw(st.integers(0, 4))
    if kind == 0:
        p = list(range(1, n + 1))
    elif kind == 1:
        p = list(range(n, 0, -1))
    elif kind == 2:
        k = draw(st.integers(0, n - 1)) if n > 0 else 0
        base = list(range(1, n + 1))
        p = base[k:] + base[:k]
    else:
        p = draw(st.permutations(list(range(1, n + 1))))
    return "%d %d %d\n%s\n" % (n, a, b, " ".join(map(str, p)))


def inputs():
    return _gen()
