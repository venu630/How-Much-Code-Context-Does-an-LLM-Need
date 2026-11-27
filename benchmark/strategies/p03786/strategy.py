# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3\n3 1 4\n",
    "5\n1 1 1 1 1\n",
    "6\n40 1 30 2 7 20\n",
    "2\n1 1\n",
    "2\n1 3\n",
    "2\n1000000000 1000000000\n",
    "10\n1 2 4 8 16 32 64 128 256 513\n",
    "8\n1 3 9 27 81 243 729 2187\n",
    "5\n1000000000 1 1 1 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        a = draw(st.lists(st.integers(1, 10**9), min_size=n, max_size=n))
    elif mode == 1:
        a = []
        cur = draw(st.integers(1, 5))
        for _ in range(n):
            a.append(min(cur, 10**9))
            mult = draw(st.sampled_from([1, 2, 2, 3, 3, 4]))
            cur = cur * mult + draw(st.integers(0, 2))
            if cur > 10**9:
                cur = draw(st.integers(1, 10))
        a = draw(st.permutations(a))
    elif mode == 2:
        a = draw(st.lists(st.integers(1, 5), min_size=n, max_size=n))
    else:
        a = draw(st.lists(st.integers(10**9 - 100, 10**9), min_size=n, max_size=n))
        if draw(st.booleans()):
            a[0] = draw(st.integers(1, 100))
    return "%d\n%s\n" % (n, " ".join(map(str, a)))


def inputs():
    return _gen()
