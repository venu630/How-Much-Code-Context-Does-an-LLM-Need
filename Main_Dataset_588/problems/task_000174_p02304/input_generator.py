import hypothesis.strategies as st


def _fmt(segs):
    lines = [str(len(segs))]
    for s in segs:
        lines.append("%d %d %d %d" % s)
    return "\n".join(lines) + "\n"


@st.composite
def _lines_segments(draw, lo, hi, nlines_max, per_line_max, horizontal):
    # Pick distinct line positions; on each line, place disjoint non-touching intervals.
    nlines = draw(st.integers(0, nlines_max))
    positions = draw(st.lists(st.integers(lo, hi), min_size=nlines,
                              max_size=nlines, unique=True))
    segs = []
    span = hi - lo + 1
    for p in positions:
        k = draw(st.integers(1, max(1, min(per_line_max, span // 2))))
        coords = sorted(draw(st.lists(st.integers(lo, hi), min_size=2 * k,
                                      max_size=2 * k, unique=True)))
        for i in range(k):
            a, b = coords[2 * i], coords[2 * i + 1]
            if draw(st.booleans()):
                a, b = b, a
            if horizontal:
                segs.append((a, p, b, p))
            else:
                segs.append((p, a, p, b))
    return segs


@st.composite
def _gen(draw):
    mode = draw(st.sampled_from(["tiny", "small", "mid", "big"]))
    if mode == "tiny":
        lo, hi = 0, 6
        nl, pl = 4, 2
    elif mode == "small":
        lo, hi = -20, 20
        nl, pl = 12, 3
    elif mode == "mid":
        lo, hi = -1000, 1000
        nl, pl = 40, 2
    else:
        lo, hi = -10**9, 10**9
        nl, pl = 30, 2
    h = draw(_lines_segments(lo, hi, nl, pl, True))
    v = draw(_lines_segments(lo, hi, nl, pl, False))
    segs = h + v
    if not segs:
        a = draw(st.integers(lo, hi - 1))
        b = draw(st.integers(a + 1, hi))
        c = draw(st.integers(lo, hi))
        if draw(st.booleans()):
            segs = [(a, c, b, c)]
        else:
            segs = [(c, a, c, b)]
    segs = segs[:200]
    segs = draw(st.permutations(segs))
    return _fmt(list(segs))


def inputs():
    return _gen()


EXAMPLES = [
    "6\n2 2 2 5\n1 3 5 3\n4 1 4 4\n5 2 7 2\n6 1 6 3\n6 5 6 7\n",
    "1\n0 0 1 0\n",
    "1\n5 7 5 3\n",
    "2\n-1000000000 0 1000000000 0\n0 -1000000000 0 1000000000\n",
    "2\n10 5 0 5\n3 9 3 5\n",
    "4\n0 0 2 0\n0 2 2 2\n0 0 0 2\n2 2 2 0\n",
    "3\n0 0 1 0\n3 0 5 0\n4 -1 4 1\n",
    "5\n0 1 10 1\n0 2 10 2\n0 3 10 3\n5 0 5 4\n7 4 7 0\n",
]
