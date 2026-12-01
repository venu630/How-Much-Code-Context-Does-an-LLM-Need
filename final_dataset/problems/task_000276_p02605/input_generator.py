from hypothesis import strategies as st

DIRS = "URDL"


def _fmt(items):
    return str(len(items)) + "\n" + "".join("%d %d %s\n" % (x, y, d) for x, y, d in items)


EXAMPLES = [
    "2\n11 1 U\n11 47 D\n",
    "4\n20 30 U\n30 20 R\n20 10 D\n10 20 L\n",
    "8\n168 224 U\n130 175 R\n111 198 D\n121 188 L\n201 116 U\n112 121 R\n145 239 D\n185 107 L\n",
    "1\n0 0 U\n",
    "2\n5 0 U\n0 5 R\n",
    "2\n10 5 D\n15 0 L\n",
    "2\n5 0 U\n10 5 L\n",
    "2\n5 10 D\n0 5 R\n",
    "2\n0 200000 R\n200000 0 U\n",
    "200\n" + "".join("%d %d %s\n" % (i, 200 - i, "URDL"[i % 4]) for i in range(200)),
]


@st.composite
def inputs(draw):
    bound = draw(st.sampled_from([2, 5, 10, 30, 100, 1000, 200000]))
    pts = {}

    # random points
    n_rand = draw(st.integers(0, 40))
    for _ in range(n_rand):
        x = draw(st.integers(0, bound))
        y = draw(st.integers(0, bound))
        d = draw(st.sampled_from(DIRS))
        if (x, y) not in pts:
            pts[(x, y)] = d

    # colliding groups around a meeting point
    n_groups = draw(st.integers(0, 15))
    for _ in range(n_groups):
        cx = draw(st.integers(0, bound))
        cy = draw(st.integers(0, bound))
        dist = draw(st.integers(1, max(1, bound)))
        sel = draw(st.lists(st.sampled_from(DIRS), min_size=1, max_size=4, unique=True))
        for d in sel:
            if d == "U":
                p = (cx, cy - dist)
            elif d == "D":
                p = (cx, cy + dist)
            elif d == "R":
                p = (cx - dist, cy)
            else:
                p = (cx + dist, cy)
            if 0 <= p[0] <= 200000 and 0 <= p[1] <= 200000 and p not in pts:
                pts[p] = d

    if not pts:
        x = draw(st.integers(0, 200000))
        y = draw(st.integers(0, 200000))
        pts[(x, y)] = draw(st.sampled_from(DIRS))

    items = [(x, y, d) for (x, y), d in pts.items()][:200]
    items = draw(st.permutations(items))
    return _fmt(items)
