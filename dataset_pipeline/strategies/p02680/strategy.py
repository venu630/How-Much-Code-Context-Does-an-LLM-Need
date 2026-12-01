import hypothesis.strategies as st


def _fmt(ns, ew):
    lines = [f"{len(ns)} {len(ew)}"]
    for a, b, c in ns:
        lines.append(f"{a} {b} {c}")
    for d, e, f in ew:
        lines.append(f"{d} {e} {f}")
    return "\n".join(lines) + "\n"


def _fix_ns(a, b, c):
    # segment (a,c)-(b,c); contains origin iff c==0 and a<=0<=b
    if c == 0 and a <= 0 <= b:
        c = 1
    return (a, b, c)


def _fix_ew(d, e, f):
    if d == 0 and e <= 0 <= f:
        d = 1
    return (d, e, f)


@st.composite
def _seg_pair(draw, lo, hi):
    u = draw(st.integers(lo, hi - 1))
    v = draw(st.integers(u + 1, hi))
    w = draw(st.integers(lo, hi))
    return u, v, w


@st.composite
def _gen(draw):
    big = draw(st.sampled_from([False, False, False, True]))
    if big:
        lo, hi = -10**9, 10**9
    else:
        r = draw(st.sampled_from([2, 5, 10, 30]))
        lo, hi = -r, r
    box = draw(st.booleans())
    ns, ew = [], []
    if box:
        # box with p,q,r,s >= 1 within limits
        lim = min(hi, 10**9)
        p = draw(st.integers(1, lim))
        q = draw(st.integers(1, lim))
        r_ = draw(st.integers(1, lim))
        s = draw(st.integers(1, lim))
        ns.append((-p, q, -r_))
        ns.append((-p, q, s))
        ew.append((-p, -r_, s))
        ew.append((q, -r_, s))
    n_extra = draw(st.integers(0 if box else 1, 40))
    m_extra = draw(st.integers(0 if box else 1, 40))
    for _ in range(n_extra):
        u, v, w = draw(_seg_pair(lo, hi))
        ns.append(_fix_ns(u, v, w))
    for _ in range(m_extra):
        u, v, w = draw(_seg_pair(lo, hi))
        ew.append(_fix_ew(w, u, v))
    if not ns:
        ns.append((1, 2, 3))
    if not ew:
        ew.append((3, 1, 2))
    ns = draw(st.permutations(ns))
    ew = draw(st.permutations(ew))
    return _fmt(ns, ew)


def inputs():
    return _gen()


EXAMPLES = [
    "5 6\n1 2 0\n0 1 1\n0 2 2\n-3 4 -1\n-2 6 3\n1 0 1\n0 1 2\n2 0 2\n-1 -4 5\n3 -2 4\n1 2 4\n",
    "6 1\n-3 -1 -2\n-3 -1 1\n-2 -1 2\n1 4 -2\n1 4 -1\n1 4 1\n3 1 4\n",
    "1 1\n1 2 3\n3 1 2\n",
    "2 2\n-1 1 -1\n-1 1 1\n-1 -1 1\n1 -1 1\n",
    "2 2\n-1000000000 1000000000 -1000000000\n-1000000000 1000000000 1000000000\n-1000000000 -1000000000 1000000000\n1000000000 -1000000000 1000000000\n",
    "2 2\n-1 0 -1\n0 1 1\n-1 -1 1\n1 -1 1\n",
    "1 1\n-1000000000 1000000000 1\n1 -1000000000 1000000000\n",
    "2 2\n-5 5 -2\n-5 5 3\n-4 -2 3\n2 -3 4\n",
    _fmt([(-k - 1, k + 1, -k - 1) for k in range(50)] + [(-k - 1, k + 1, k + 1) for k in range(50)],
         [(-k - 1, -k - 1, k + 1) for k in range(50)] + [(k + 1, -k - 1, k + 1) for k in range(50)]),
]
