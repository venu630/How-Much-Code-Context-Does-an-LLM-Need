import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, ps, aa):
    return "%d\n%s\n%s\n" % (n, " ".join(map(str, ps)), " ".join(map(str, aa)))


EXAMPLES = [
    "5\n0 1 2 3\n2 4 0 1 3\n",
    "5\n0 1 2 2\n4 3 1 2 0\n",
    "2\n0\n1 0\n",
    "2\n0\n0 1\n",
    _fmt(200, list(range(199)), list(range(199, -1, -1))),
    _fmt(200, [0] * 199, [(i + 1) % 200 for i in range(200)]),
    _fmt(150, [(i - 1) // 2 for i in range(1, 150)], [(i * 7) % 150 for i in range(150)]),
    _fmt(100, [i - 1 if i % 2 == 1 else max(0, i - 2) for i in range(1, 100)],
         list(range(99, -1, -1))),
    _fmt(6, [0, 0, 1, 1, 2], [0, 1, 2, 3, 5, 4]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 8), st.integers(2, 40), st.integers(2, 200)))
    shape = draw(st.sampled_from(["random", "path", "star", "caterpillar", "binary", "recent"]))
    ps = []
    for i in range(1, n):
        if shape == "random":
            p = draw(st.integers(0, i - 1))
        elif shape == "path":
            p = i - 1
        elif shape == "star":
            p = 0
        elif shape == "caterpillar":
            p = i - 1 if i % 2 == 1 else max(0, i - 2)
        elif shape == "binary":
            p = (i - 1) // 2
        else:
            p = draw(st.integers(max(0, i - 3), i - 1))
        ps.append(p)
    mode = draw(st.sampled_from(["perm", "perm", "perm", "reverse", "shift", "near", "identity"]))
    if mode == "perm":
        aa = list(draw(st.permutations(list(range(n)))))
    elif mode == "reverse":
        aa = list(range(n - 1, -1, -1))
    elif mode == "shift":
        k = draw(st.integers(1, n - 1))
        aa = [(i + k) % n for i in range(n)]
    elif mode == "near":
        aa = list(range(n))
        swaps = draw(st.lists(st.tuples(st.integers(0, n - 1), st.integers(0, n - 1)),
                              min_size=1, max_size=5))
        for x, y in swaps:
            aa[x], aa[y] = aa[y], aa[x]
    else:
        aa = list(range(n))
    return _fmt(n, ps, aa)


def inputs():
    return _gen()
