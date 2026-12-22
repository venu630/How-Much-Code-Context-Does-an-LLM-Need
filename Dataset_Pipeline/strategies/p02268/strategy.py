# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "5\n1 2 3 4 5\n3\n3 4 1\n",
    "5\n1 1 2 2 3\n2\n1 2\n",
    "2\n0 0\n2\n0 1000000000\n",
    "2\n0 1000000000\n2\n0 1000000000\n",
    "3\n5 5 5\n2\n4 6\n",
    "200\n" + " ".join(str(i * 5) for i in range(200)) + "\n200\n" + " ".join(str(i * 3) for i in range(200)) + "\n",
    "4\n999999997 999999998 999999999 1000000000\n3\n1000000000 0 999999998\n",
]


@st.composite
def _gen(draw):
    small = draw(st.booleans())
    hi = draw(st.sampled_from([10, 100, 1000])) if small else 10**9
    vals = st.integers(min_value=0, max_value=hi)
    n = draw(st.integers(min_value=2, max_value=200))
    S = sorted(draw(st.lists(vals, min_size=n, max_size=n)))
    q = draw(st.integers(min_value=2, max_value=min(200, hi + 1)))
    pool = sorted(set(S))
    T = []
    seen = set()
    attempts = 0
    while len(T) < q and attempts < q * 20:
        attempts += 1
        if draw(st.booleans()):
            v = draw(st.sampled_from(pool))
        else:
            v = draw(vals)
        if v not in seen:
            seen.add(v)
            T.append(v)
    # fill deterministically if needed
    c = 0
    while len(T) < 2:
        if c not in seen:
            seen.add(c)
            T.append(c)
        c += 1
    return "%d\n%s\n%d\n%s\n" % (n, " ".join(map(str, S)), len(T), " ".join(map(str, T)))


def inputs():
    return _gen()
