# MASK_UNREACHABLE
from hypothesis import strategies as st

LIM = 10**8

def _fmt(n, m, s, p):
    lines = [f"{n} {m}"]
    lines += [f"{a} {b}" for a, b in s]
    lines += [f"{c} {d}" for c, d in p]
    return "\n".join(lines) + "\n"

EXAMPLES = [
    "2 2\n2 0\n0 0\n-1 0\n1 0\n",
    "3 4\n10 10\n-10 -10\n3 3\n1 2\n2 3\n3 5\n3 5\n",
    "5 5\n-100000000 -100000000\n-100000000 100000000\n100000000 -100000000\n100000000 100000000\n0 0\n0 0\n100000000 100000000\n100000000 -100000000\n-100000000 100000000\n-100000000 -100000000\n",
    "1 1\n0 0\n0 0\n",
    "1 3\n0 0\n1 0\n0 1\n-1 0\n",
    "2 1\n100000000 100000000\n-100000000 -100000000\n100000000 -100000000\n",
    _fmt(50, 50, [(i * 4000000 - 100000000, -i * 4000000 + 100000000) for i in range(50)],
         [((i % 7) * 1000 - 3000, (i % 5) * 1000) for i in range(50)]),
]

@st.composite
def _gen(draw):
    n = draw(st.integers(1, 50))
    m = draw(st.integers(1, 50))
    mode = draw(st.sampled_from(["small", "full", "edge"]))
    if mode == "small":
        c = st.integers(-5, 5)
    elif mode == "edge":
        c = st.sampled_from([-LIM, -1, 0, 1, LIM])
    else:
        c = st.integers(-LIM, LIM)
    pt = st.tuples(c, c)
    s = draw(st.lists(pt, min_size=n, max_size=n))
    p = draw(st.lists(pt, min_size=m, max_size=m))
    if draw(st.booleans()) and m > 1:
        # duplicate some checkpoints for ties
        idx = draw(st.integers(0, m - 1))
        j = draw(st.integers(0, m - 1))
        p[j] = p[idx]
    return _fmt(n, m, s, p)

def inputs():
    return _gen()
