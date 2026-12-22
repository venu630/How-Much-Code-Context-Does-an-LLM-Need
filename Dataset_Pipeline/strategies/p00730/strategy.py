# MASK_UNREACHABLE
from hypothesis import strategies as st


def _valid_offsets(w, d):
    # Offsets r in [1, w+d-1] that are not corners (r != w).
    return [r for r in range(1, w + d) if r != w]


@st.composite
def _dataset(draw):
    w = draw(st.integers(min_value=1, max_value=100))
    d = draw(st.integers(min_value=1, max_value=100))
    n_target = draw(st.integers(min_value=0, max_value=100))
    pieces = [(w, d)]
    cuts = []
    for i in range(n_target):
        cuttable = [idx for idx, (pw, pd) in enumerate(pieces) if pw >= 2 or pd >= 2]
        if not cuttable:
            break
        idx = draw(st.sampled_from(cuttable))
        pw, pd = pieces[idx]
        offs = _valid_offsets(pw, pd)
        r = draw(st.sampled_from(offs))
        per = pw + pd
        kmax = (1000 - r) // per
        k = draw(st.integers(min_value=0, max_value=kmax))
        s = r + k * per
        cuts.append((idx + 1, s))
        if r < pw:
            a, b = (r, pd), (pw - r, pd)
        else:
            t = r - pw
            a, b = (pw, t), (pw, pd - t)
        if a[0] * a[1] > b[0] * b[1]:
            a, b = b, a
        del pieces[idx]
        pieces.append(a)
        pieces.append(b)
    lines = ["%d %d %d" % (len(cuts), w, d)]
    for p, s in cuts:
        lines.append("%d %d" % (p, s))
    return "\n".join(lines) + "\n"


@st.composite
def _full(draw):
    k = draw(st.integers(min_value=1, max_value=3))
    parts = [draw(_dataset()) for _ in range(k)]
    return "".join(parts) + "0 0 0\n"


def inputs():
    return _full()


EXAMPLES = [
    "3 5 6\n1 18\n2 19\n1 2\n3 4 1\n1 1\n2 1\n3 1\n0 2 5\n0 0 0\n",
    "0 1 1\n0 0 0\n",
    "1 1 2\n1 2\n0 0 0\n",
    "1 100 100\n1 999\n0 0 0\n",
    "1 3 4\n1 1000\n1 3 4\n1 2\n0 0 0\n",
    "2 10 10\n1 15\n2 25\n0 0 0\n",
    "100 100 100\n" + "".join("%d 1\n" % i for i in range(1, 100)) + "100 2\n0 0 0\n",
    "4 2 2\n1 1\n2 3\n1 3\n2 1\n0 0 0\n",
]
