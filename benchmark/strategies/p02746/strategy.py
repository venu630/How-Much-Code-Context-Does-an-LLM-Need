import math
import string
import itertools
from hypothesis import strategies as st

PAIRS = [(a, b) for a in range(3) for b in range(3) if not (a == 1 and b == 1)]
POW = [3 ** i for i in range(31)]


def _val(digits, idx):
    return sum(d[idx] * POW[i] for i, d in enumerate(digits)) + 1


@st.composite
def _query(draw):
    L = draw(st.integers(min_value=1, max_value=30))
    mode = draw(st.integers(min_value=0, max_value=3))
    p1 = [(0, 0)] * 30
    p2 = [(0, 0)] * 30
    if mode == 0:
        for i in range(L):
            p1[i] = draw(st.sampled_from(PAIRS))
            p2[i] = draw(st.sampled_from(PAIRS))
    else:
        k = draw(st.integers(min_value=0, max_value=L - 1))
        # mode 1,2: column axis (cor2 path); mode 3: row axis
        col_axis = mode != 3
        for i in range(k + 1, L):
            pr = draw(st.sampled_from(PAIRS))
            p1[i] = pr
            p2[i] = pr
        if col_axis:
            p1[k] = (draw(st.sampled_from([0, 2])), 1)
            p2[k] = (draw(st.sampled_from([0, 2])), 1)
        else:
            p1[k] = (1, draw(st.sampled_from([0, 2])))
            p2[k] = (1, draw(st.sampled_from([0, 2])))
        for i in range(k):
            p1[i] = draw(st.sampled_from(PAIRS))
            if draw(st.booleans()):
                p2[i] = p1[i]
            else:
                p2[i] = draw(st.sampled_from(PAIRS))
    if p1 == p2:
        j = PAIRS.index(p2[0])
        p2[0] = PAIRS[(j + 1) % len(PAIRS)]
    a = _val(p1, 0)
    b = _val(p1, 1)
    c = _val(p2, 0)
    d = _val(p2, 1)
    if draw(st.booleans()):
        a, b, c, d = c, d, a, b
    return "%d %d %d %d" % (a, b, c, d)


@st.composite
def _input(draw):
    qs = draw(st.lists(_query(), min_size=1, max_size=40))
    return str(len(qs)) + "\n" + "\n".join(qs) + "\n"


def inputs():
    return _input()


EXAMPLES = [
    "2\n4 2 7 4\n9 9 1 9\n",
    "2\n2 4 4 7\n9 9 9 1\n",
    "1\n1 1 1 2\n",
    "1\n1 1 205891132094649 205891132094649\n",
    "1\n1 68630377364884 205891132094649 137260754729766\n",
    "3\n1 2 3 2\n2 1 2 3\n1 1 3 3\n",
    "2\n68630377364884 1 137260754729766 205891132094649\n1 1 9 9\n",
    "4\n2 4 2 6\n1 5 9 5\n5 1 5 9\n4 5 6 5\n",
]
