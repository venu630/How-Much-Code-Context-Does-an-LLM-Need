import math
import string
import itertools
from hypothesis import strategies as st


def _path(v):
    p = [v]
    while v > 1:
        v //= 2
        p.append(v)
    return p


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 15), st.integers(16, 200)))
    mode = draw(st.sampled_from(["small", "big", "mixed", "same"]))
    items = []
    if mode == "same":
        base_w = draw(st.integers(1, 100))
        base_v = draw(st.integers(1, 100))
    for _ in range(n):
        if mode == "small":
            w = draw(st.integers(1, 20))
            val = draw(st.integers(1, 20))
        elif mode == "big":
            w = draw(st.integers(1, 100000))
            val = draw(st.integers(1, 100000))
        elif mode == "same":
            w = draw(st.sampled_from([base_w, base_w, min(100000, base_w + 1)]))
            val = draw(st.sampled_from([base_v, base_v, min(100000, base_v + 1)]))
        else:
            w = draw(st.integers(100, 130))
            val = draw(st.integers(100, 135))
        items.append((val, w))
    q = draw(st.integers(1, 60))
    queries = []
    for _ in range(q):
        if n >= 2:
            v = draw(st.one_of(st.integers(max(2, n // 2), n), st.integers(1, n),
                               st.sampled_from([n, max(2, n // 2), 2])))
        else:
            v = 1
        path = _path(v)
        ws = [items[p - 1][1] for p in path]
        total = sum(ws)
        prefs = list(itertools.accumulate(ws))
        cands = [1, 100000, min(100000, total)]
        for s in prefs:
            for d in (-1, 0, 1):
                x = s + d
                if 1 <= x <= 100000:
                    cands.append(x)
        L = draw(st.one_of(st.sampled_from(cands), st.integers(1, 100000),
                           st.integers(1, max(1, min(100000, total + 5)))))
        queries.append((v, L))
    lines = [str(n)] + [f"{a} {b}" for a, b in items] + [str(q)] + [f"{a} {b}" for a, b in queries]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()


EXAMPLES = [
    "3\n1 2\n2 3\n3 4\n3\n1 1\n2 5\n3 5\n",
    "15\n123 119\n129 120\n132 112\n126 109\n118 103\n115 109\n102 100\n130 120\n105 105\n132 115\n104 102\n107 107\n127 116\n121 104\n121 115\n8\n8 234\n9 244\n10 226\n11 227\n12 240\n13 237\n14 206\n15 227\n",
    "1\n5 5\n3\n1 1\n1 5\n1 100000\n",
    "2\n3 2\n4 3\n4\n2 5\n2 2\n2 3\n2 4\n",
    "7\n10 5\n10 5\n10 5\n10 5\n10 5\n10 5\n10 5\n5\n7 5\n7 10\n7 15\n4 11\n6 9\n",
    "4\n100000 100000\n100000 100000\n100000 100000\n100000 100000\n3\n4 100000\n4 99999\n3 1\n",
    "8\n1 1\n2 2\n3 3\n4 4\n5 5\n6 6\n7 7\n8 8\n6\n8 1\n8 3\n8 7\n8 8\n8 15\n5 6\n",
    "16\n5 3\n7 4\n6 4\n9 5\n3 2\n8 6\n4 3\n10 7\n2 1\n6 5\n7 6\n3 3\n5 4\n9 8\n1 1\n11 9\n4\n16 19\n16 12\n9 8\n13 10\n",
]
