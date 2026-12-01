import hypothesis.strategies as st


def _render(n, left, right, labels, order):
    # left/right indexed by internal index; labels maps internal -> id
    rows = [None] * n
    for k in range(n):
        l = labels[left[k]] if left[k] >= 0 else -1
        r = labels[right[k]] if right[k] >= 0 else -1
        rows[k] = "%d %d %d" % (labels[k], l, r)
    lines = [str(n)] + [rows[k] for k in order]
    return "\n".join(lines) + "\n"


@st.composite
def _tree(draw):
    n = draw(st.integers(min_value=1, max_value=25))
    left = [-1] * n
    right = [-1] * n
    slots = [(0, 0), (0, 1)]
    style = draw(st.sampled_from(["random", "random", "leftchain", "rightchain", "balanced"]))
    for k in range(1, n):
        if style == "random":
            idx = draw(st.integers(min_value=0, max_value=len(slots) - 1))
        elif style == "leftchain":
            idx = len(slots) - 2 if draw(st.integers(0, 4)) else draw(st.integers(0, len(slots) - 1))
        elif style == "rightchain":
            idx = len(slots) - 1 if draw(st.integers(0, 4)) else draw(st.integers(0, len(slots) - 1))
        else:
            idx = 0
        p, side = slots.pop(idx)
        if side == 0:
            left[p] = k
        else:
            right[p] = k
        slots.append((k, 0))
        slots.append((k, 1))
    labels = draw(st.permutations(list(range(n))))
    order = draw(st.permutations(list(range(n))))
    return _render(n, left, right, list(labels), list(order))


def inputs():
    return _tree()


def _chain(n, side):
    lines = [str(n)]
    for i in range(n):
        c = i + 1 if i + 1 < n else -1
        if side == 0:
            lines.append("%d %d -1" % (i, c))
        else:
            lines.append("%d -1 %d" % (i, c))
    return "\n".join(lines) + "\n"


def _complete(n):
    lines = [str(n)]
    for i in range(n):
        l = 2 * i + 1 if 2 * i + 1 < n else -1
        r = 2 * i + 2 if 2 * i + 2 < n else -1
        lines.append("%d %d %d" % (i, l, r))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "9\n0 1 4\n1 2 3\n2 -1 -1\n3 -1 -1\n4 5 8\n5 6 7\n6 -1 -1\n7 -1 -1\n8 -1 -1\n",
    "1\n0 -1 -1\n",
    "2\n1 0 -1\n0 -1 -1\n",
    "2\n0 -1 1\n1 -1 -1\n",
    _chain(25, 0),
    _chain(25, 1),
    _complete(25),
    "5\n3 -1 -1\n4 0 2\n0 3 -1\n2 -1 1\n1 -1 -1\n",
    "3\n2 0 1\n0 -1 -1\n1 -1 -1\n",
]
