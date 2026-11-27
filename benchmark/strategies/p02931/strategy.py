import hypothesis.strategies as st

EXAMPLES = [
    "6 2 2\n2 2 2\n1 1 8\n1 1 5\n1 2 9\n1 2 7\n2 1 4\n",
    "13 5 6\n1 3 35902\n4 6 19698\n4 6 73389\n3 6 3031\n3 1 4771\n1 4 4784\n2 1 36357\n2 1 24830\n5 6 50219\n4 6 22645\n1 2 30739\n1 4 68417\n1 5 78537\n",
    "1 100000 100000\n1 1 1\n",
    # chain building ranks, then else branch (smaller rank root first)
    "5 3 3\n1 1 100\n1 2 90\n2 1 80\n3 3 70\n3 1 60\n",
    "4 1 1\n1 1 5\n1 1 5\n1 1 5\n1 1 5\n",
    "6 3 3\n1 1 10\n2 2 10\n3 3 10\n1 2 10\n2 3 10\n3 1 10\n",
    "5 1 5\n1 1 3\n1 2 4\n1 3 5\n1 4 6\n1 5 7\n",
    "5 5 1\n1 1 3\n2 1 4\n3 1 5\n4 1 6\n5 1 7\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        h = draw(st.integers(1, 6))
        w = draw(st.integers(1, 6))
        n = draw(st.integers(1, 30))
    elif mode == 1:
        h = draw(st.integers(1, 30))
        w = draw(st.integers(1, 30))
        n = draw(st.integers(1, 200))
    elif mode == 2:
        h = draw(st.integers(1, 100000))
        w = draw(st.integers(1, 100000))
        n = draw(st.integers(1, 200))
    else:
        h = draw(st.integers(1, 15))
        w = draw(st.integers(1, 15))
        n = draw(st.integers(1, 200))
    amax = draw(st.sampled_from([3, 10, 100000]))
    if mode == 2:
        rmax = min(h, draw(st.integers(1, 20)))
        cmax = min(w, draw(st.integers(1, 20)))
        rows = draw(st.lists(st.integers(1, h), min_size=1, max_size=rmax))
        cols = draw(st.lists(st.integers(1, w), min_size=1, max_size=cmax))
        rs = st.sampled_from(rows)
        cs = st.sampled_from(cols)
    else:
        rs = st.integers(1, h)
        cs = st.integers(1, w)
    lines = ["%d %d %d" % (n, h, w)]
    for _ in range(n):
        r = draw(rs)
        c = draw(cs)
        a = draw(st.integers(1, amax))
        lines.append("%d %d %d" % (r, c, a))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
