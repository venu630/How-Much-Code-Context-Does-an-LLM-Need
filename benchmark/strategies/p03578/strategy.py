# MASK_UNREACHABLE
# The region of interest lies inside dijkstra_heap, which the program never calls.
# The ImportError comes from `from fractions import gcd` in the reference program.
# That import runs before any input is read, so no input can avoid it.
# The generator below still produces inputs that are valid for the problem.
# It also avoids the IndexError the reference raises when a T value exceeds every remaining D value.
from hypothesis import strategies as st


def _fix(D, T):
    D = list(D)
    while True:
        d = sorted(D)
        crash = None
        for i in sorted(T):
            idx = 0
            while idx < len(d) and d[idx] < i:
                idx += 1
            if idx == len(d):
                crash = i
                break
            if d[idx] != i:
                break
            del d[idx]
        if crash is None:
            return D
        D.append(crash)


def _fmt(D, T):
    return "%d\n%s\n%d\n%s\n" % (len(D), " ".join(map(str, D)), len(T), " ".join(map(str, T)))


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        hi = draw(st.sampled_from([1, 3, 5, 10]))
    elif mode == 1:
        hi = draw(st.sampled_from([100, 1000]))
    else:
        hi = 10**9
    if mode == 3:
        pool = draw(st.lists(st.integers(1, 10**9), min_size=1, max_size=8))
        val = st.sampled_from(pool)
    else:
        val = st.integers(1, hi)
    D = draw(st.lists(val, min_size=1, max_size=100))
    kind = draw(st.integers(0, 2))
    if kind == 0:
        perm = draw(st.permutations(D))
        k = draw(st.integers(1, len(D)))
        T = list(perm[:k])
    elif kind == 1:
        perm = draw(st.permutations(D))
        k = draw(st.integers(1, len(D)))
        T = list(perm[:k])
        extra = draw(st.lists(val, min_size=1, max_size=5))
        T = T + extra
        T = list(draw(st.permutations(T)))[:100]
    else:
        T = draw(st.lists(val, min_size=1, max_size=100))
    D = _fix(D, T)
    return _fmt(D, T)


def inputs():
    return _gen()


EXAMPLES = [
    "5\n3 1 4 1 5\n3\n5 4 3\n",
    "7\n100 200 500 700 1200 1600 2000\n6\n100 200 500 700 1600 1600\n",
    "15\n1 2 2 3 3 3 4 4 4 4 5 5 5 5 5\n9\n5 4 3 2 1 2 3 4 5\n",
    "1\n1\n1\n1\n",
    "1\n1000000000\n1\n1000000000\n",
    "2\n5 10\n1\n3\n",
    "3\n1000000000 1000000000 1\n3\n1 1000000000 1000000000\n",
    "200\n" + " ".join(str(i % 7 + 1) for i in range(200)) + "\n150\n" + " ".join(str(i % 7 + 1) for i in range(150)) + "\n",
    "4\n2 2 9 9\n3\n2 2 2\n",
]
