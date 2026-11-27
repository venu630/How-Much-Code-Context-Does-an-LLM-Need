import hypothesis.strategies as st

EXAMPLES = [
    "1 2 3 4\n6 7 8 0\n5 10 11 12\n9 13 14 15\n",
    "1 2 3 4\n5 6 7 8\n9 10 11 12\n13 14 0 15\n",
    "1 2 3 4\n5 6 7 8\n9 10 11 0\n13 14 15 12\n",
    "0 1 2 3\n5 6 7 4\n9 10 11 8\n13 14 15 12\n",
    "5 1 2 3\n9 6 7 4\n13 10 11 8\n0 14 15 12\n",
    "1 2 3 4\n5 6 7 8\n9 10 12 15\n13 14 11 0\n",
    "1 2 3 4\n5 6 7 8\n9 10 15 11\n13 14 12 0\n",
]


def _neighbors(p):
    x, y = p % 4, p // 4
    r = []
    if x > 0:
        r.append(p - 1)
    if x < 3:
        r.append(p + 1)
    if y > 0:
        r.append(p - 4)
    if y < 3:
        r.append(p + 4)
    return r


def _fmt(board):
    lines = []
    for r in range(4):
        lines.append(" ".join(str(v) for v in board[r * 4:(r + 1) * 4]))
    return "\n".join(lines) + "\n"


@st.composite
def _walk(draw):
    length = draw(st.one_of(st.integers(1, 12), st.integers(10, 40)))
    choices = draw(st.lists(st.integers(0, 11), min_size=length, max_size=length))
    board = list(range(1, 16)) + [0]
    pos = 15
    prev = -1
    for c in choices:
        nb = [q for q in _neighbors(pos) if q != prev]
        q = nb[c % len(nb)]
        board[pos] = board[q]
        board[q] = 0
        prev = pos
        pos = q
    if board == list(range(1, 16)) + [0]:
        # avoid the trivial zero-move case; do one move
        q = 14
        board[15] = board[q]
        board[q] = 0
    return _fmt(board)


@st.composite
def _loops(draw):
    # walk around 2x2 blocks repeatedly to create cycles / alternative paths
    board = list(range(1, 16)) + [0]
    pos = 15
    prev = -1
    k = draw(st.integers(1, 8))
    for _ in range(k):
        # choose a cycle direction pattern
        pattern = draw(st.sampled_from([(-1, -4, 1, 4), (-4, -1, 4, 1)]))
        reps = draw(st.integers(1, 3))
        for _ in range(reps):
            for d in pattern:
                q = pos + d
                if q not in _neighbors(pos):
                    continue
                board[pos] = board[q]
                board[q] = 0
                prev = pos
                pos = q
        # random extra move
        nb = _neighbors(pos)
        q = nb[draw(st.integers(0, len(nb) - 1))]
        board[pos] = board[q]
        board[q] = 0
        prev = pos
        pos = q
    if board == list(range(1, 16)) + [0]:
        q = 11
        board[15] = board[q]
        board[q] = 0
    return _fmt(board)


def inputs():
    return st.one_of(_walk(), _walk(), _loops())
