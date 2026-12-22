# MASK_UNREACHABLE
import hypothesis.strategies as st


def _fmt(n, left, right, order):
    lines = [str(n)]
    for v in order:
        lines.append("%d %d %d" % (v, left[v], right[v]))
    return "\n".join(lines) + "\n"


def _left_chain(n):
    left = {i: (i + 1 if i + 1 < n else -1) for i in range(n)}
    right = {i: -1 for i in range(n)}
    return _fmt(n, left, right, list(range(n)))


def _right_chain(n):
    right = {i: (i + 1 if i + 1 < n else -1) for i in range(n)}
    left = {i: -1 for i in range(n)}
    return _fmt(n, left, right, list(range(n))[::-1])


def _heap(n):
    left = {i: (2 * i + 1 if 2 * i + 1 < n else -1) for i in range(n)}
    right = {i: (2 * i + 2 if 2 * i + 2 < n else -1) for i in range(n)}
    return _fmt(n, left, right, list(range(n)))


EXAMPLES = [
    "1\n0 -1 -1\n",
    "9\n0 1 4\n1 2 3\n2 -1 -1\n3 -1 -1\n4 5 8\n5 6 7\n6 -1 -1\n7 -1 -1\n8 -1 -1\n",
    "2\n1 0 -1\n0 -1 -1\n",
    "2\n0 -1 1\n1 -1 -1\n",
    "3\n2 -1 -1\n0 -1 -1\n1 2 0\n",
    _left_chain(25),
    _right_chain(25),
    _heap(25),
    "5\n4 -1 3\n3 2 -1\n2 -1 1\n1 0 -1\n0 -1 -1\n",
]


@st.composite
def _tree(draw):
    n = draw(st.integers(min_value=1, max_value=25))
    perm = draw(st.permutations(list(range(n))))
    left = {v: -1 for v in range(n)}
    right = {v: -1 for v in range(n)}
    mode = draw(st.sampled_from(["random", "deep", "bushy"]))
    for i in range(1, n):
        slots = []
        for p in perm[:i]:
            if left[p] == -1:
                slots.append((p, 0))
            if right[p] == -1:
                slots.append((p, 1))
        if mode == "deep":
            # prefer slots of the most recently added nodes
            recent = set(perm[max(0, i - 1):i])
            cand = [s for s in slots if s[0] in recent] or slots
        elif mode == "bushy":
            early = set(perm[:max(1, (i + 1) // 2)])
            cand = [s for s in slots if s[0] in early] or slots
        else:
            cand = slots
        idx = draw(st.integers(min_value=0, max_value=len(cand) - 1))
        p, side = cand[idx]
        if side == 0:
            left[p] = perm[i]
        else:
            right[p] = perm[i]
    order = draw(st.permutations(list(range(n))))
    return _fmt(n, left, right, order)


def inputs():
    return _tree()
