# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "6 5\n4 7 10 6 5\n",
    "10 5\n4 7 10 6 5\n",
    "100 0\n\n",
    "1 0\n\n",
    "50 1\n50\n",
    "1 1\n1\n",
    "100 3\n100 99 98\n",
    "50 99\n" + " ".join(str(i) for i in range(1, 101) if i != 1) + "\n",
    "50 99\n" + " ".join(str(i) for i in range(1, 101) if i != 100) + "\n",
    "50 98\n" + " ".join(str(i) for i in range(1, 101) if i not in (1, 99)) + "\n",
]


@st.composite
def _gen(draw):
    X = draw(st.integers(1, 100))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        N = draw(st.integers(0, 99))
        perm = draw(st.permutations(list(range(1, 101))))
        ps = list(perm[:N])
    elif mode == 1:
        lo = draw(st.integers(max(1, X - 50), X))
        hi = draw(st.integers(X, min(100, X + 50)))
        ps = list(range(lo, hi + 1))
        if len(ps) >= 100:
            ps = ps[:99]
        extra = draw(st.lists(st.integers(1, 100), max_size=20, unique=True))
        s = set(ps)
        for e in extra:
            if len(s) >= 99:
                break
            s.add(e)
        ps = sorted(s)
        ps = draw(st.permutations(ps))
    elif mode == 2:
        ps = []
    else:
        missing = draw(st.lists(st.integers(1, 100), min_size=1, max_size=3, unique=True))
        ps = [i for i in range(1, 101) if i not in missing]
        ps = draw(st.permutations(ps))
    ps = list(ps)
    return "%d %d\n%s\n" % (X, len(ps), " ".join(map(str, ps)))


def inputs():
    return _gen()
