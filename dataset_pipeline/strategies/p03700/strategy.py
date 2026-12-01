# MASK_UNREACHABLE
import math
from hypothesis import strategies as st


def _true_answer(h, A, B):
    hmax = max(h)
    lo, hi = 0, (hmax + B - 1) // B
    d = A - B
    while lo < hi:
        m = (lo + hi) // 2
        need = 0
        for x in h:
            r = x - B * m
            if r > 0:
                need += (r + d - 1) // d
        if need <= m:
            hi = m
        else:
            lo = m + 1
    return lo


def _safe(h, A, B):
    # reference program needs the answer to be <= max(h)//B, otherwise it loops forever
    return _true_answer(h, A, B) <= max(h) // B


def _fmt(A, B, h):
    return "%d %d %d\n" % (len(h), A, B) + "".join("%d\n" % x for x in h)


EXAMPLES = [
    "4 5 3\n8\n7\n4\n2\n",
    "2 10 4\n20\n20\n",
    "5 2 1\n900000000\n900000000\n1000000000\n1000000000\n1000000000\n",
    "1 2 1\n1\n",
    "1 1000000000 1\n1000000000\n",
    "3 3 2\n5\n6\n7\n",
    _fmt(1000000000, 1, [1000000000] * 200),
    _fmt(7, 3, [i * 37 % 1000 + 10 for i in range(1, 151)]),
    _fmt(1000000000, 999999999, [1000000000]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=draw(st.sampled_from([3, 10, 50, 200]))))
    hcap = draw(st.sampled_from([10, 100, 10**4, 10**6, 10**9]))
    if draw(st.booleans()):
        base = draw(st.integers(min_value=1, max_value=hcap))
        h = [draw(st.integers(min_value=max(1, base - 5), max_value=min(10**9, base + 5))) for _ in range(n)]
    else:
        h = draw(st.lists(st.integers(min_value=1, max_value=hcap), min_size=n, max_size=n))
    acap = draw(st.sampled_from([3, 10, 1000, 10**6, 10**9]))
    A = draw(st.integers(min_value=2, max_value=acap))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        B = 1
    elif mode == 1:
        B = A - 1
    else:
        B = draw(st.integers(min_value=1, max_value=A - 1))
    if not _safe(h, A, B):
        B2 = max(1, min(B, max(h) // (n + 1)))
        if B2 < A and _safe(h, A, B2):
            B = B2
        else:
            B = 1
    return _fmt(A, B, h)


def inputs():
    return _gen()
