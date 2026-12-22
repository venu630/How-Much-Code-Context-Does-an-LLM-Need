import math
import string
import itertools
from hypothesis import strategies as st


EXAMPLES = [
    "4 3\n1 2 3\n2 3 4\n3 4 5\n2\n2 3\n1 4\n",
    "4 6\n1 3 5\n4 1 10\n2 4 6\n3 2 2\n3 4 5\n2 1 3\n1\n2 3\n",
    "2 1\n1 2 7\n1\n1 2\n",
    "3 2\n1 2 1000000000\n2 3 1000000000\n3\n1 2\n2 3\n1 3\n",
    "3 3\n1 2 1\n2 3 1\n3 1 1\n2\n1 3\n3 2\n",
    "5 7\n1 2 1\n1 2 2\n2 3 5\n3 4 5\n4 5 5\n5 1 5\n2 4 3\n4\n1 5\n2 3\n4 1\n3 5\n",
    "6 5\n1 2 1\n1 3 2\n1 4 3\n1 5 4\n1 6 5\n3\n2 6\n3 4\n5 1\n",
    "6 5\n1 2 5\n2 3 4\n3 4 3\n4 5 2\n5 6 1\n2\n1 6\n3 4\n",
]


@st.composite
def _gen(draw):
    big = draw(st.booleans())
    if big:
        N = draw(st.integers(3, 150))
    else:
        N = draw(st.integers(2, 12))
    perm = draw(st.permutations(list(range(1, N + 1))))
    wmode = draw(st.sampled_from(["small", "big", "one"]))
    if wmode == "small":
        wst = st.integers(1, 5)
    elif wmode == "big":
        wst = st.integers(1, 10**9)
    else:
        wst = st.just(1)
    edges = []
    for i in range(1, N):
        p = draw(st.integers(0, i - 1))
        edges.append((perm[i], perm[p], draw(wst)))
    extra = draw(st.integers(0, min(200, 2 * N)))
    for _ in range(extra):
        a = draw(st.integers(1, N))
        b = draw(st.integers(1, N - 1))
        if b >= a:
            b += 1
        edges.append((a, b, draw(wst)))
    order = draw(st.permutations(list(range(len(edges)))))
    edges = [edges[i] for i in order]
    edges = [(b, a, c) if draw(st.booleans()) else (a, b, c) for a, b, c in edges]
    Q = draw(st.integers(1, 60))
    qs = []
    for _ in range(Q):
        s = draw(st.integers(1, N))
        t = draw(st.integers(1, N - 1))
        if t >= s:
            t += 1
        qs.append((s, t))
    lines = ["%d %d" % (N, len(edges))]
    lines += ["%d %d %d" % e for e in edges]
    lines.append(str(Q))
    lines += ["%d %d" % q for q in qs]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
