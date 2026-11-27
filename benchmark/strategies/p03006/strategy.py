import hypothesis.strategies as st

LIM = 10**9


def _fmt(pts):
    lines = [str(len(pts))] + ["%d %d" % (x, y) for x, y in pts]
    return "\n".join(lines) + "\n"


def _dedupe(pts):
    seen = set()
    out = []
    for p in pts:
        if p not in seen:
            seen.add(p)
            out.append(p)
    return out


EXAMPLES = [
    "2\n1 1\n2 2\n",
    "3\n1 4\n4 6\n7 8\n",
    "4\n1 1\n1 2\n2 1\n2 2\n",
    "1\n0 0\n",
    "2\n-1000000000 -1000000000\n1000000000 1000000000\n",
    _fmt([(-1000000000 + 3 * i, 500 - 7 * i) for i in range(50)]),
    _fmt([(i, j) for i in range(7) for j in range(7)]),
    _fmt([(1000000000, 1000000000), (-1000000000, 1000000000),
          (1000000000, -1000000000), (-1000000000, -1000000000), (0, 0)]),
    _fmt([(i * 2, 0) for i in range(10)] + [(i * 2 + 1, 5) for i in range(10)]),
]


@st.composite
def _gen(draw):
    mode = draw(st.sampled_from(["small", "small", "large", "ap", "ap", "grid"]))
    nmax = draw(st.sampled_from([5, 12, 30, 50]))
    if mode == "small":
        r = draw(st.integers(1, 6))
        n = draw(st.integers(1, min(nmax, (2 * r + 1) ** 2)))
        pts = draw(st.lists(st.tuples(st.integers(-r, r), st.integers(-r, r)),
                            min_size=n, max_size=n, unique=True))
    elif mode == "large":
        n = draw(st.integers(1, nmax))
        pts = draw(st.lists(st.tuples(st.integers(-LIM, LIM), st.integers(-LIM, LIM)),
                            min_size=n, max_size=n, unique=True))
    elif mode == "ap":
        big = draw(st.booleans())
        sr = 10**6 if big else 5
        p = draw(st.integers(-sr, sr))
        q = draw(st.integers(-sr, sr))
        if p == 0 and q == 0:
            p = 1
        nlines = draw(st.integers(1, 5))
        pts = []
        for _ in range(nlines):
            bx = draw(st.integers(-1000, 1000))
            by = draw(st.integers(-1000, 1000))
            ln = draw(st.integers(1, max(1, nmax // nlines)))
            for k in range(ln):
                x, y = bx + k * p, by + k * q
                if abs(x) <= LIM and abs(y) <= LIM:
                    pts.append((x, y))
        extra = draw(st.lists(st.tuples(st.integers(-20, 20), st.integers(-20, 20)),
                              max_size=3))
        pts = _dedupe(pts + extra)[:50]
        if not pts:
            pts = [(0, 0)]
        order = draw(st.permutations(list(range(len(pts)))))
        pts = [pts[i] for i in order]
    else:
        a = draw(st.integers(1, 7))
        b = draw(st.integers(1, max(1, min(7, 50 // a))))
        dx = draw(st.integers(1, 1000))
        dy = draw(st.integers(1, 1000))
        ox = draw(st.integers(-10**6, 10**6))
        oy = draw(st.integers(-10**6, 10**6))
        pts = [(ox + i * dx, oy + j * dy) for i in range(a) for j in range(b)]
        order = draw(st.permutations(list(range(len(pts)))))
        pts = [pts[i] for i in order]
    return _fmt(pts)


def inputs():
    return _gen()
