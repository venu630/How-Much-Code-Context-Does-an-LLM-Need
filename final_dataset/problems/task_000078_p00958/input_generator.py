import hypothesis.strategies as st


def _collinear(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) == 0


def _ok(pts, p):
    if p in pts:
        return False
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            if _collinear(pts[i], pts[j], p):
                return False
    return True


def _fmt(pts):
    return str(len(pts)) + "\n" + "".join("%d %d\n" % p for p in pts)


EXAMPLES = [
    "4\n0 0\n1 1\n0 2\n2 4\n",
    "8\n0 0\n0 5\n2 2\n2 7\n3 -2\n5 0\n4 -2\n8 2\n",
    "6\n0 0\n0 5\n3 -2\n3 5\n5 0\n5 7\n",
    "2\n-1000 1000\n1000 -1000\n",
    _fmt([(i, i * i) for i in range(14)]),
    _fmt([(i, i ** 3) for i in range(1, 11)]),
    _fmt([(-i, -i * i) for i in range(12)]),
    "4\n-1000 -1000\n1000 -1000\n1000 1000\n-1000 1000\n",
    "2\n0 0\n0 1\n",
]


@st.composite
def _gen(draw):
    m = 2 * draw(st.integers(1, 6))
    mode = draw(st.sampled_from(["small", "full", "parallel", "parallel"]))
    cands = []
    if mode == "small":
        r = draw(st.integers(3, 20))
        cands = draw(st.lists(st.tuples(st.integers(-r, r), st.integers(-r, r)),
                              min_size=m, max_size=60))
    elif mode == "full":
        cands = draw(st.lists(st.tuples(st.integers(-1000, 1000), st.integers(-1000, 1000)),
                              min_size=m, max_size=40))
    else:
        r = draw(st.sampled_from([10, 50, 1000]))
        lim = r // 2
        vecs = draw(st.lists(st.tuples(st.integers(-lim, lim), st.integers(-lim, lim)),
                             min_size=1, max_size=3))
        bases = draw(st.lists(st.tuples(st.integers(-lim, lim), st.integers(-lim, lim)),
                              min_size=m, max_size=40))
        for k, b in enumerate(bases):
            v = vecs[k % len(vecs)]
            cands.append(b)
            cands.append((b[0] + v[0], b[1] + v[1]))
    pts = []
    for p in cands:
        if len(pts) >= m:
            break
        if -1000 <= p[0] <= 1000 and -1000 <= p[1] <= 1000 and _ok(pts, p):
            pts.append(p)
    k = draw(st.integers(0, 2000))
    while len(pts) < m:
        k += 1
        p = ((k * 37) % 2001 - 1000, (k * k * 13 + k) % 2001 - 1000)
        if _ok(pts, p):
            pts.append(p)
    pts = draw(st.permutations(pts))
    return _fmt(list(pts))


def inputs():
    return _gen()
