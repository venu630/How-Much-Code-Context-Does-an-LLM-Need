import hypothesis.strategies as st

GOAL = [1, 2, 3, 4, 5, 6, 7, 8, 0]

NEIGH = {
    0: [1, 3],
    1: [0, 2, 4],
    2: [1, 5],
    3: [0, 4, 6],
    4: [1, 3, 5, 7],
    5: [2, 4, 8],
    6: [3, 7],
    7: [4, 6, 8],
    8: [5, 7],
}


def _fmt(state):
    rows = []
    for r in range(3):
        rows.append(" ".join(str(x) for x in state[3 * r:3 * r + 3]))
    return "\n".join(rows) + "\n"


def _walk(choices, no_back):
    s = list(GOAL)
    sp = 8
    prev = -1
    for c in choices:
        opts = NEIGH[sp]
        if no_back:
            filtered = [o for o in opts if o != prev]
            if filtered:
                opts = filtered
        nxt = opts[c % len(opts)]
        s[sp], s[nxt] = s[nxt], s[sp]
        prev = sp
        sp = nxt
    return s


EXAMPLES = [
    "1 3 0\n4 2 5\n7 8 6\n",
    "1 2 3\n4 5 6\n7 0 8\n",
    "1 2 3\n4 5 0\n7 8 6\n",
    "1 2 3\n4 5 6\n0 7 8\n",
    "0 1 2\n4 5 3\n7 8 6\n",
    "4 1 2\n7 5 3\n8 6 0\n",
    "4 1 2\n0 5 3\n7 8 6\n",
    "1 0 2\n4 5 3\n7 8 6\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=14))
    choices = draw(st.lists(st.integers(min_value=0, max_value=11), min_size=n, max_size=n))
    no_back = draw(st.booleans())
    s = _walk(choices, no_back)
    if s == GOAL:
        # force one move away from goal
        s = list(GOAL)
        s[8], s[7] = s[7], s[8]
    return _fmt(s)


def inputs():
    return _gen()
