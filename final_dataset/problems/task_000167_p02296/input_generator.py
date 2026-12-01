import hypothesis.strategies as st

LIM = 10000

def fmt(qs):
    lines = [str(len(qs))]
    for q in qs:
        lines.append(" ".join(map(str, q)))
    return "\n".join(lines) + "\n"

@st.composite
def random_query(draw):
    c = st.integers(-LIM, LIM)
    while True:
        q = [draw(c) for _ in range(8)]
        if (q[0], q[1]) != (q[2], q[3]) and (q[4], q[5]) != (q[6], q[7]):
            return q

@st.composite
def small_query(draw):
    c = st.integers(-3, 3)
    while True:
        q = [draw(c) for _ in range(8)]
        if (q[0], q[1]) != (q[2], q[3]) and (q[4], q[5]) != (q[6], q[7]):
            return q

@st.composite
def collinear_query(draw):
    dx = draw(st.integers(-10, 10))
    dy = draw(st.integers(-10, 10))
    if dx == 0 and dy == 0:
        dx = 1
    bx = draw(st.integers(-1000, 1000))
    by = draw(st.integers(-1000, 1000))
    t = st.integers(-50, 50)
    while True:
        ts = [draw(t) for _ in range(4)]
        if ts[0] != ts[1] and ts[2] != ts[3]:
            break
    q = []
    for k in ts:
        q += [bx + k * dx, by + k * dy]
    return q

@st.composite
def parallel_query(draw):
    dx = draw(st.integers(-10, 10))
    dy = draw(st.integers(-10, 10))
    if dx == 0 and dy == 0:
        dy = 1
    bx = draw(st.integers(-1000, 1000))
    by = draw(st.integers(-1000, 1000))
    ox = draw(st.integers(-20, 20))
    oy = draw(st.integers(-20, 20))
    t = st.integers(-50, 50)
    while True:
        ts = [draw(t) for _ in range(4)]
        if ts[0] != ts[1] and ts[2] != ts[3]:
            break
    return [bx + ts[0] * dx, by + ts[0] * dy, bx + ts[1] * dx, by + ts[1] * dy,
            bx + ox + ts[2] * dx, by + oy + ts[2] * dy, bx + ox + ts[3] * dx, by + oy + ts[3] * dy]

@st.composite
def shared_endpoint_query(draw):
    c = st.integers(-100, 100)
    while True:
        a = (draw(c), draw(c)); b = (draw(c), draw(c)); d = (draw(c), draw(c))
        if a != b and a != d:
            break
    order = draw(st.integers(0, 3))
    s1 = [a, b] if order & 1 else [b, a]
    s2 = [a, d] if order & 2 else [d, a]
    return [s1[0][0], s1[0][1], s1[1][0], s1[1][1], s2[0][0], s2[0][1], s2[1][0], s2[1][1]]

def inputs():
    q = st.one_of(random_query(), small_query(), collinear_query(),
                  parallel_query(), shared_endpoint_query())
    return st.lists(q, min_size=1, max_size=40).map(fmt)

EXAMPLES = [
    "3\n0 0 1 0 0 1 1 1\n0 0 1 0 2 1 1 2\n-1 0 1 0 0 1 0 -1\n",
    "1\n0 0 1 0 2 0 3 0\n",
    "4\n0 0 4 0 1 0 2 0\n0 0 4 0 -3 0 -1 0\n0 0 4 0 5 0 9 0\n0 0 4 0 4 0 6 0\n",
    "1\n-10000 -10000 10000 10000 10000 -10000 -10000 10000\n",
    "2\n-10000 -10000 -9999 -10000 10000 10000 9999 10000\n0 0 0 1 0 2 0 3\n",
    "3\n0 0 2 2 1 1 3 3\n0 0 2 2 3 3 5 5\n0 0 1 1 0 1 1 2\n",
    "2\n0 0 1 0 1 0 1 1\n5 5 0 0 0 0 -5 5\n",
    "1\n0 0 10 0 3 0 3 5\n",
]
