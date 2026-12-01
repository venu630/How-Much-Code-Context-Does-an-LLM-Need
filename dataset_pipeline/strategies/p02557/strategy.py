import hypothesis.strategies as st


def _fmt(n, a, b):
    return "%d\n%s\n%s\n" % (n, " ".join(map(str, a)), " ".join(map(str, b)))


def _runs_ok(n, a, b):
    # Simulate the reference program; return False if it would raise IndexError.
    ac = [0] * (n + 10)
    bc = [0] * (n + 10)
    for i in range(n):
        ac[a[i]] += 1
        bc[b[i]] += 1
    q = []
    for i in range(n + 10):
        if ac[i] + bc[i] > n:
            return True
        if bc[i]:
            q.append((-ac[i] - bc[i], i))
    for i in range(n):
        if not q:
            return False
        m = min(q)
        q.remove(m)
        cx, x = m
        if x == a[i]:
            if not q:
                return False
            m2 = min(q)
            q.remove(m2)
            cy, y = m2
            bc[y] -= 1
            if bc[y]:
                q.append((cy + 1, y))
            q.append((cx, x))
        else:
            bc[x] -= 1
            if bc[x]:
                q.append((cx + 1, x))
    return True


EXAMPLES = [
    "6\n1 1 1 2 2 3\n1 1 1 2 2 3\n",
    "3\n1 1 2\n1 1 3\n",
    "1\n1\n1\n",
    "2\n1 2\n1 2\n",
    "2\n1 2\n1 1\n",
    _fmt(200, list(range(1, 201)), list(range(1, 201))),
    _fmt(200, [1] * 200, [1] * 200),
    "5\n1 2 3 4 5\n5 5 5 5 5\n",
]


@st.composite
def _one(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(1, 200)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        a = draw(st.lists(st.integers(1, n), min_size=n, max_size=n))
        b = draw(st.lists(st.integers(1, n), min_size=n, max_size=n))
    elif mode == 1:
        k = draw(st.integers(1, min(n, 5)))
        vals = draw(st.lists(st.integers(1, n), min_size=k, max_size=k, unique=True))
        a = draw(st.lists(st.sampled_from(vals), min_size=n, max_size=n))
        b = draw(st.lists(st.sampled_from(vals), min_size=n, max_size=n))
    elif mode == 2:
        k = draw(st.integers(1, n))
        a = draw(st.lists(st.integers(1, k), min_size=n, max_size=n))
        b = list(a)
    else:
        v = draw(st.integers(1, n))
        ca = draw(st.integers(0, n))
        cb = draw(st.integers(0, max(0, n - ca)))
        others = [x for x in range(1, n + 1) if x != v]
        if not others:
            others = [v]
        a = [v] * ca + draw(st.lists(st.sampled_from(others), min_size=n - ca, max_size=n - ca))
        b = [v] * cb + draw(st.lists(st.sampled_from(others), min_size=n - cb, max_size=n - cb))
    a.sort()
    b.sort()
    return n, a, b


@st.composite
def _gen(draw):
    for _ in range(6):
        n, a, b = draw(_one())
        if _runs_ok(n, a, b):
            return _fmt(n, a, b)
    m = draw(st.integers(1, 100)) * 2
    return _fmt(m, list(range(1, m + 1)), list(range(1, m + 1)))


def inputs():
    return _gen()
