import math
import string
import itertools
from hypothesis import strategies as st


def _count_le(X, v):
    lo, hi = 0, len(X)
    while lo < hi:
        m = (lo + hi) // 2
        if X[m] <= v:
            lo = m + 1
        else:
            hi = m
    return lo


def _simulate(D, A, pairs):
    """Returns (hit_region, crashed)."""
    XH = sorted([list(p) for p in pairs])
    N = len(XH)
    X = [p[0] for p in XH]
    begin = 0
    last = XH[0][0] + 2 * D
    end = _count_le(X, last)
    hit = False
    for _ in range(10 * N + 10):
        need = -(-XH[begin][1] // A)
        for i in range(begin, end):
            if i == N:
                break
            XH[i][1] -= need * A
        for i in range(begin, end):
            if XH[i][1] > 0:
                begin = i
                last = XH[begin][0] + 2 * D
                for j in range(end, N):
                    if XH[j][1] > last:
                        end = j
                        break
                    elif j == N - 1:
                        end = N
                        break
                break
            elif i == N - 1:
                return hit, False
            elif i == end - 1:
                hit = True
                begin = end
                last = XH[begin][0] + 2 * D
                for j in range(end, N):
                    if XH[j][1] > last:
                        return hit, True
                    elif j == N - 1:
                        end = N
                        break
    return hit, False


def _fmt(D, A, pairs):
    lines = ["%d %d %d" % (len(pairs), D, A)]
    for x, h in pairs:
        lines.append("%d %d" % (x, h))
    return "\n".join(lines) + "\n"


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 6), st.integers(1, 30), st.integers(1, 200)))
    dmode = draw(st.integers(0, 3))
    if dmode == 0:
        D = 0
    elif dmode == 1:
        D = draw(st.integers(0, 10))
    elif dmode == 2:
        D = draw(st.integers(0, 10000))
    else:
        D = draw(st.integers(0, 10 ** 9))
    A = draw(st.one_of(st.integers(1, 5), st.integers(1, 1000), st.integers(1, 10 ** 9)))
    start = draw(st.one_of(st.integers(0, 10), st.integers(0, 10 ** 8)))
    gmode = draw(st.integers(0, 2))
    gaps = []
    for _ in range(n - 1):
        if gmode == 0:
            g = draw(st.integers(1, max(1, min(4 * 10 ** 6, 2 * D + 1))))
        elif gmode == 1:
            g = draw(st.one_of(st.integers(1, max(1, min(4 * 10 ** 6, 2 * D + 1))),
                               st.integers(min(4 * 10 ** 6, 2 * D + 1), 4 * 10 ** 6)))
        else:
            g = draw(st.integers(1, 4 * 10 ** 6))
        gaps.append(g)
    xs = [start]
    for g in gaps:
        xs.append(xs[-1] + g)
    hmode = draw(st.integers(0, 3))
    hs = []
    for i in range(n):
        if hmode == 0:
            h = draw(st.integers(1, 10))
        elif hmode == 1:
            h = draw(st.integers(1, max(1, xs[0] + 2 * D)))
        elif hmode == 2:
            h = draw(st.integers(1, 10 ** 6))
        else:
            h = draw(st.integers(1, 10 ** 9))
        hs.append(h)
    pairs = list(zip(xs, hs))
    hit, crash = _simulate(D, A, pairs)
    if crash:
        if xs[0] + 2 * D < 1:
            xs = [x + 1 for x in xs]
        cap = xs[0] + 2 * D
        hs = [min(h, cap) for h in hs]
        pairs = list(zip(xs, hs))
    pairs = draw(st.permutations(pairs))
    return _fmt(D, A, list(pairs))


def inputs():
    return _gen()


EXAMPLES = [
    "3 3 2\n1 2\n5 4\n9 2\n",
    "9 4 1\n1 5\n2 4\n3 3\n4 2\n5 1\n6 2\n7 3\n8 4\n9 5\n",
    "1 0 1\n0 1\n",
    "3 0 1\n10 5\n20 3\n30 7\n",
    "2 1 3\n100 4\n200 9\n",
    "5 1000000000 1000000000\n0 1\n1000000000 1000000000\n500 999999999\n7 3\n123456789 1000000000\n",
    "200 0 1\n" + "".join("%d %d\n" % (1000 * (i + 1), i + 1) for i in range(200)),
    "4 2 3\n30 2\n10 7\n20 6\n40 9\n",
    "1 0 1000000000\n1000000000 1000000000\n",
]
