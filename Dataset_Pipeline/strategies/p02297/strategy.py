# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(pts):
    return str(len(pts)) + "\n" + "".join("%d %d\n" % (x, y) for x, y in pts)


@st.composite
def _polygon(draw):
    n = draw(st.integers(min_value=3, max_value=100))
    bound = draw(st.sampled_from([5, 50, 1000, 10000]))
    bound = max(bound, n)  # need enough distinct x values
    bound = min(bound, 10000)
    xs = draw(st.lists(st.integers(min_value=-bound, max_value=bound),
                       min_size=n, max_size=n, unique=True))
    xs.sort()
    c = draw(st.integers(min_value=-bound + 1, max_value=bound - 1))
    mids = xs[1:-1]
    sides = draw(st.lists(st.booleans(), min_size=len(mids), max_size=len(mids)))
    lower = []
    upper = []
    for x, s in zip(mids, sides):
        if s:
            y = draw(st.integers(min_value=-bound, max_value=c - 1))
            lower.append((x, y))
        else:
            y = draw(st.integers(min_value=c + 1, max_value=bound))
            upper.append((x, y))
    pts = [(xs[0], c)] + lower + [(xs[-1], c)] + list(reversed(upper))
    if draw(st.booleans()):
        # swap x/y flips orientation; reverse to restore CCW
        pts = [(y, x) for x, y in pts][::-1]
    if draw(st.booleans()):
        pts = [(-x, -y) for x, y in pts]
    k = draw(st.integers(min_value=0, max_value=len(pts) - 1))
    pts = pts[k:] + pts[:k]
    return _fmt(pts)


def inputs():
    return _polygon()


EXAMPLES = [
    "3\n0 0\n2 2\n-1 1\n",
    "4\n0 0\n1 1\n1 2\n0 2\n",
    "4\n-10000 -10000\n10000 -10000\n10000 10000\n-10000 10000\n",
    "3\n-10000 -10000\n10000 -10000\n-10000 10000\n",
    "5\n0 0\n4 0\n4 4\n2 1\n0 4\n",
    "6\n0 0\n3 0\n3 3\n2 3\n1 1\n0 3\n",
    "3\n0 0\n1 0\n0 1\n",
    "100\n-10000 0\n"
    + "".join("%d %d\n" % (-9800 + 400 * i, -10000 if i % 2 == 0 else -1) for i in range(49))
    + "10000 0\n"
    + "".join("%d %d\n" % (-9700 + 400 * i, 10000 if i % 2 == 0 else 1) for i in range(48, -1, -1)),
]
