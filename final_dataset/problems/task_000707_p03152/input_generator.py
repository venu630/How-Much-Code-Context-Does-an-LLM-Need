from hypothesis import strategies as st

EXAMPLES = [
    "2 2\n4 3\n3 4\n",
    "3 3\n5 9 7\n3 6 9\n",
    "2 2\n4 4\n4 4\n",
    "14 13\n158 167 181 147 178 151 179 182 176 169 180 129 175 168\n181 150 178 179 167 180 176 169 182 177 175 159 173\n",
    "1 1\n1\n1\n",
    "1 5\n5\n1 2 3 4 5\n",
    "5 1\n1 2 3 4 5\n5\n",
    "3 2\n6 4 2\n6 5\n",
    "2 3\n6 5\n6 4 2\n",
    "40 50\n" + " ".join(str(2000 - i) for i in range(40)) + "\n" + " ".join(str(2000 - 39 - i) if i > 0 else "2000" for i in range(50)) + "\n",
]


def _fmt(n, m, a, b):
    return "%d %d\n%s\n%s\n" % (n, m, " ".join(map(str, a)), " ".join(map(str, b)))


@st.composite
def _from_grid(draw):
    n = draw(st.integers(1, 60))
    mmax = max(1, min(60, 3000 // n))
    m = draw(st.integers(1, mmax))
    nm = n * m
    perm = draw(st.permutations(list(range(1, nm + 1))))
    a = [max(perm[i * m:(i + 1) * m]) for i in range(n)]
    b = [max(perm[i * m + j] for i in range(n)) for j in range(m)]
    return _fmt(n, m, a, b)


@st.composite
def _distinct_random(draw):
    n = draw(st.integers(1, 50))
    mmax = max(1, min(50, 3000 // n))
    m = draw(st.integers(1, mmax))
    nm = n * m
    include_max = draw(st.booleans())
    a = draw(st.lists(st.integers(1, nm), min_size=n, max_size=n, unique=True))
    b = draw(st.lists(st.integers(1, nm), min_size=m, max_size=m, unique=True))
    if include_max:
        if nm not in a:
            a[0] = nm
        if nm not in b:
            b[0] = nm
    return _fmt(n, m, a, b)


@st.composite
def _dups(draw):
    n = draw(st.integers(1, 30))
    m = draw(st.integers(1, 30))
    nm = n * m
    a = draw(st.lists(st.integers(1, nm), min_size=n, max_size=n))
    b = draw(st.lists(st.integers(1, nm), min_size=m, max_size=m))
    return _fmt(n, m, a, b)


def inputs():
    return st.one_of(_from_grid(), _from_grid(), _from_grid(), _distinct_random(), _dups())
