# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(n, m, rows):
    lines = [f"{n} {m}"]
    for r in rows:
        lines.append(" ".join(map(str, [len(r)] + list(r))))
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "3 4\n2 1 3\n3 1 2 3\n2 3 2\n",
    "5 5\n4 2 3 4 5\n4 1 3 4 5\n4 1 2 4 5\n4 1 2 3 5\n4 1 2 3 4\n",
    "1 30\n3 5 10 30\n",
    "1 1\n1 1\n",
    _fmt(30, 30, [list(range(1, 31))] * 30),
    _fmt(30, 30, [list(range(30, 0, -1))] * 30),
    _fmt(2, 3, [[1], [2]]),
    _fmt(30, 1, [[1]] * 30),
]


@st.composite
def inputs(draw):
    n = draw(st.integers(1, 30))
    m = draw(st.integers(1, 30))
    foods = list(range(1, m + 1))
    mode = draw(st.integers(0, 2))
    common = []
    if mode == 1:
        common = draw(st.lists(st.sampled_from(foods), unique=True, min_size=1, max_size=m))
    rows = []
    for _ in range(n):
        extra = draw(st.lists(st.sampled_from(foods), unique=True,
                              min_size=0 if common else 1, max_size=m))
        s = list(common) + [x for x in extra if x not in common]
        perm = draw(st.permutations(s))
        rows.append(list(perm))
    return _fmt(n, m, rows)
