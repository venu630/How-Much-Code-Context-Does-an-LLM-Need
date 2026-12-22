# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "4 5 8\n1 1\n1 4\n1 5\n2 3\n3 1\n3 2\n3 4\n4 4\n",
    "10 10 20\n1 1\n1 4\n1 9\n2 5\n3 10\n4 2\n4 7\n5 9\n6 4\n6 6\n6 7\n7 1\n7 3\n7 7\n8 1\n8 5\n8 10\n9 2\n10 4\n10 9\n",
    "1000000000 1000000000 0\n",
    "3 3 1\n2 2\n",
    "3 3 9\n1 1\n1 2\n1 3\n2 1\n2 2\n2 3\n3 1\n3 2\n3 3\n",
    "1000000000 1000000000 4\n1 1\n1000000000 1000000000\n500000000 500000000\n500000001 500000001\n",
    "3 1000000000 3\n1 1\n2 1000000000\n3 500\n",
    "5 5 1\n1 1\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        H = draw(st.integers(3, 15))
        W = draw(st.integers(3, 15))
        cells = [(a, b) for a in range(1, H + 1) for b in range(1, W + 1)]
        maxn = min(len(cells), 80)
        pts = draw(st.lists(st.sampled_from(cells), min_size=1, max_size=maxn, unique=True))
    elif mode == 1:
        H = draw(st.integers(3, 10**9))
        W = draw(st.integers(3, 10**9))
        h = min(H, draw(st.integers(1, 12)))
        w = min(W, draw(st.integers(1, 12)))
        oy = draw(st.integers(0, H - h))
        ox = draw(st.integers(0, W - w))
        cells = [(oy + a, ox + b) for a in range(1, h + 1) for b in range(1, w + 1)]
        pts = draw(st.lists(st.sampled_from(cells), min_size=1, max_size=min(len(cells), 80), unique=True))
    elif mode == 2:
        H = draw(st.integers(3, 10**9))
        W = draw(st.integers(3, 10**9))
        rows = sorted(set([1, 2, 3, H, max(1, H - 1), max(1, H - 2)]))
        cols = sorted(set([1, 2, 3, W, max(1, W - 1), max(1, W - 2)]))
        cells = [(a, b) for a in rows for b in cols]
        pts = draw(st.lists(st.sampled_from(cells), min_size=0, max_size=len(cells), unique=True))
    else:
        H = draw(st.integers(3, 60))
        W = draw(st.integers(3, 60))
        pts = draw(st.lists(
            st.tuples(st.integers(1, H), st.integers(1, W)),
            min_size=0, max_size=150, unique=True))
    lines = ["%d %d %d" % (H, W, len(pts))]
    for a, b in pts:
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
