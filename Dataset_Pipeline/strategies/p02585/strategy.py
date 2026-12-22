# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, k, p, c):
    return "%d %d\n%s\n%s\n" % (n, k, " ".join(map(str, p)), " ".join(map(str, c)))


EXAMPLES = [
    "5 2\n2 4 5 1 3\n3 4 -10 -8 8\n",
    "2 3\n2 1\n10 -7\n",
    "3 3\n3 1 2\n-1000 -2000 -3000\n",
    "10 58\n9 1 6 7 8 4 3 2 10 5\n695279662 988782657 -119067776 382975538 -151885171 -177220596 -169777795 37619092 389386780 980092719\n",
    "2 1\n2 1\n-1000000000 -1000000000\n",
    "4 1000\n2 1 4 3\n1000000000 1000000000 -5 7\n",
    "6 6\n2 3 4 5 6 1\n1 -1 1 -1 1 -1\n",
    "3 7\n2 3 1\n0 0 0\n",
]


def _derange(perm):
    p = list(perm)
    n = len(p)
    f = [i for i in range(n) if p[i] == i]
    if len(f) >= 2:
        vals = [p[i] for i in f]
        vals = vals[1:] + vals[:1]
        for i, v in zip(f, vals):
            p[i] = v
    elif len(f) == 1:
        a = f[0]
        b = 0 if a != 0 else 1
        p[a], p[b] = p[b], p[a]
    return p


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    perm = draw(st.permutations(list(range(n))))
    p = [x + 1 for x in _derange(perm)]
    mode = draw(st.integers(0, 2))
    if mode == 0:
        k = draw(st.integers(1, n))
    elif mode == 1:
        k = draw(st.integers(n + 1, n + 2000))
    else:
        k = draw(st.sampled_from([1, n, n + 1]))
    cm = draw(st.integers(0, 3))
    if cm == 0:
        cs = st.integers(-10**9, 10**9)
    elif cm == 1:
        cs = st.integers(-10, 10)
    elif cm == 2:
        cs = st.integers(-10**9, -1)
    else:
        cs = st.integers(0, 10**9)
    c = draw(st.lists(cs, min_size=n, max_size=n))
    return _fmt(n, k, p, c)


def inputs():
    return _gen()
