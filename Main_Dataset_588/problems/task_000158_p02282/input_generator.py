import math
import string
import itertools
from hypothesis import strategies as st


def _build(n, order, labels):
    left = [-1] * n
    right = [-1] * n
    root = order[0]
    for k in order[1:]:
        cur = root
        while True:
            if k < cur:
                if left[cur] == -1:
                    left[cur] = k
                    break
                cur = left[cur]
            else:
                if right[cur] == -1:
                    right[cur] = k
                    break
                cur = right[cur]
    pre = []
    stack = [root]
    while stack:
        x = stack.pop()
        pre.append(x)
        if right[x] != -1:
            stack.append(right[x])
        if left[x] != -1:
            stack.append(left[x])
    ino = list(range(n))
    pre_l = [labels[x] for x in pre]
    ino_l = [labels[x] for x in ino]
    return "%d\n%s\n%s\n" % (n, " ".join(map(str, pre_l)), " ".join(map(str, ino_l)))


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=40))
    mode = draw(st.integers(min_value=0, max_value=5))
    if mode == 0:
        order = list(range(n))
    elif mode == 1:
        order = list(range(n - 1, -1, -1))
    else:
        order = list(draw(st.permutations(list(range(n)))))
    labels = list(draw(st.permutations(list(range(1, n + 1)))))
    return _build(n, order, labels)


def inputs():
    return _gen()


def _balanced_order(lo, hi, out):
    if lo > hi:
        return
    m = (lo + hi) // 2
    out.append(m)
    _balanced_order(lo, m - 1, out)
    _balanced_order(m + 1, hi, out)


def _bal(n):
    o = []
    _balanced_order(0, n - 1, o)
    return o


EXAMPLES = [
    "5\n1 2 3 4 5\n3 2 4 1 5\n",
    "4\n1 2 3 4\n1 2 3 4\n",
    "1\n1\n1\n",
    "2\n1 2\n2 1\n",
    "2\n2 1\n2 1\n",
    "40\n" + " ".join(map(str, range(1, 41))) + "\n" + " ".join(map(str, range(1, 41))) + "\n",
    "40\n" + " ".join(map(str, range(1, 41))) + "\n" + " ".join(map(str, range(40, 0, -1))) + "\n",
    "7\n4 2 1 3 6 5 7\n1 2 3 4 5 6 7\n",
    _build(40, _bal(40), [((i * 7) % 40) + 1 for i in range(40)]),
]
