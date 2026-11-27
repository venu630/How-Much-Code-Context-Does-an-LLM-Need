import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(n, p, edges):
    lines = [f"{n} {len(edges)}", " ".join(map(str, p))]
    lines += [f"{x} {y}" for x, y in edges]
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "5 2\n5 3 1 4 2\n1 3\n5 4\n",
    "3 2\n3 2 1\n1 2\n2 3\n",
    "10 8\n5 3 6 8 7 10 9 1 2 4\n3 1\n4 1\n5 9\n2 5\n6 5\n3 5\n8 9\n7 9\n",
    "5 1\n1 2 3 4 5\n1 5\n",
    "2 1\n2 1\n1 2\n",
    "2 1\n1 2\n2 1\n",
    _fmt(200, list(range(200, 0, -1)), [(i, i + 1) for i in range(1, 200)]),
    _fmt(200, list(range(1, 201)), [(1, 200)]),
    _fmt(200, [((i * 7) % 200) + 1 for i in range(200)],
         [(i, i + 2) for i in range(1, 199, 3)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        p = draw(st.permutations(list(range(1, n + 1))))
    elif mode == 1:
        p = list(range(1, n + 1))
    else:
        p = list(range(1, n + 1))
        k = draw(st.integers(min_value=0, max_value=min(10, n)))
        for _ in range(k):
            a = draw(st.integers(min_value=0, max_value=n - 1))
            b = draw(st.integers(min_value=0, max_value=n - 1))
            p[a], p[b] = p[b], p[a]
    cap = min(200, n * (n - 1) // 2)
    local = draw(st.booleans())

    @st.composite
    def pair(d):
        x = d(st.integers(min_value=1, max_value=n))
        if local and n > 2:
            off = d(st.integers(min_value=1, max_value=min(3, n - 1)))
            y = x + off if x + off <= n else x - off
            if y < 1:
                y = 1 if x != 1 else 2
        else:
            y = d(st.integers(min_value=1, max_value=n - 1))
            if y >= x:
                y += 1
        return (x, y)

    maxm = draw(st.integers(min_value=1, max_value=cap))
    edges = draw(st.lists(pair(), min_size=1, max_size=maxm,
                          unique_by=lambda t: (min(t), max(t))))
    edges = [e for e in edges if e[0] != e[1]]
    if not edges:
        edges = [(1, 2)]
    return _fmt(n, p, edges)


def inputs():
    return _gen()
