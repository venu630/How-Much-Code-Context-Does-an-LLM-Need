# MASK_UNREACHABLE
# Note: dijkstra_heap (lines 71-81) is never called by the main program.
# The reference's `from fractions import gcd` fails before input is read on Python 3.9+;
# no input can change that.
from hypothesis import strategies as st


@st.composite
def _perm(draw):
    mode = draw(st.integers(0, 3))
    if draw(st.booleans()):
        n = draw(st.integers(2, 10))
    else:
        n = draw(st.integers(2, 200))
    p = list(draw(st.permutations(list(range(1, n + 1)))))
    if mode == 0:
        p = list(range(1, n + 1))
    elif mode == 1:
        pass
    else:
        pos = {v: i for i, v in enumerate(p)}
        if mode == 2:
            idxs = draw(st.lists(st.integers(0, n - 1), max_size=n))
        else:
            idxs = list(range(n))
        for i in idxs:
            v = i + 1
            j = pos[v]
            if j != i:
                w = p[i]
                p[i], p[j] = v, w
                pos[v] = i
                pos[w] = j
            if mode == 3 and draw(st.integers(0, 4)) == 0:
                if i + 1 < n:
                    a, b = p[i], p[i + 1]
                    p[i], p[i + 1] = b, a
                    pos[a] = i + 1
                    pos[b] = i
    return "%d\n%s\n" % (n, " ".join(map(str, p)))


def inputs():
    return _perm()


EXAMPLES = [
    "5\n1 4 3 5 2\n",
    "2\n1 2\n",
    "2\n2 1\n",
    "9\n1 2 4 9 5 8 7 3 6\n",
    "3\n1 2 3\n",
    "3\n2 1 3\n",
    "4\n2 1 4 3\n",
    "200\n" + " ".join(str(i) for i in range(1, 201)) + "\n",
    "200\n" + " ".join(str(i) for i in range(200, 0, -1)) + "\n",
    "6\n1 3 2 4 6 5\n",
]
