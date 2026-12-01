import hypothesis.strategies as st

EXAMPLES = [
    "4 2 3\n0 1 3 1\n1 1 4 1\n2 0 2 2\n",
    "2 2 4\n0 0 2 2\n2 0 0 1\n0 2 1 2\n1 1 2 1\n",
    "5 5 7\n0 0 2 4\n2 3 4 5\n3 5 5 2\n5 5 5 4\n0 3 5 1\n2 2 4 4\n0 5 4 1\n",
    "1 1 2\n0 0 1 1\n1 0 0 1\n",
    "1 1 1\n1 0 0 0\n",
    "1 1 1\n0 0 1 0\n",
    "3 3 3\n3 3 0 3\n1 0 2 3\n2 0 3 0\n",
    "3 3 1\n0 1 0 2\n",
    "100000000 100000000 2\n0 0 100000000 100000000\n5 100000000 100000000 7\n",
    "4 4 3\n0 4 4 4\n1 4 3 4\n2 0 0 2\n",
]


def _xaxis(p, C):
    return p[1] == 0 or p[1] == C


@st.composite
def _gen(draw):
    big = draw(st.integers(0, 4)) == 0
    if big:
        R = draw(st.integers(1, 10**8))
        C = draw(st.integers(1, 10**8))
    else:
        R = draw(st.integers(1, 8))
        C = draw(st.integers(1, 8))

    top_bot = st.tuples(st.integers(0, R), st.sampled_from([0, C]))
    sides = st.tuples(st.sampled_from([0, R]), st.integers(0, C))
    opts = [top_bot, top_bot, sides]
    if R >= 2 and C >= 2:
        opts.append(st.tuples(st.integers(1, R - 1), st.integers(1, C - 1)))
    pt = st.one_of(*opts)

    total = (R + 1) * (C + 1)
    maxsz = min(60, total)
    pts = draw(st.lists(pt, min_size=2, max_size=maxsz, unique=True))
    if len(pts) % 2 == 1:
        pts = pts[:-1]

    mode = draw(st.integers(0, 3))
    if mode <= 1:
        # bias: pair each x-axis point with some other point so condition reaches region
        swap = draw(st.booleans())
        if swap:
            # yaxis variant: pair side points first
            A = [p for p in pts if p[0] == 0 or p[0] == R]
            B = [p for p in pts if not (p[0] == 0 or p[0] == R)]
        else:
            A = [p for p in pts if _xaxis(p, C)]
            B = [p for p in pts if not _xaxis(p, C)]
        rest = A + B
        # take pairs: one from A, then rest arbitrary
        pairs = []
        if len(A) == 0:
            pairs = [(pts[i], pts[i + 1]) for i in range(0, len(pts), 2)]
        else:
            nA = len(A)
            # number of pairs = min(nA, len(pts)//2)
            npairs = min(nA, len(pts) // 2)
            firsts = A[:npairs]
            others = A[npairs:] + B
            others = others[:npairs]
            if len(others) < npairs:
                npairs = len(others)
                firsts = firsts[:npairs]
            if npairs == 0:
                pairs = [(pts[0], pts[1])]
            else:
                others = draw(st.permutations(others))
                pairs = list(zip(firsts, others))
    else:
        perm = draw(st.permutations(pts))
        pairs = [(perm[i], perm[i + 1]) for i in range(0, len(perm), 2)]

    lines = []
    for a, b in pairs:
        if draw(st.booleans()):
            a, b = b, a
        lines.append("%d %d %d %d" % (a[0], a[1], b[0], b[1]))
    order = draw(st.permutations(list(range(len(lines)))))
    lines = [lines[i] for i in order]
    return "%d %d %d\n" % (R, C, len(lines)) + "\n".join(lines) + "\n"


def inputs():
    return _gen()
