# MASK_UNREACHABLE
import hypothesis.strategies as st

REGION_CHARS = ".+-0123456789"
ALL_CHARS = "<>^v_|?.@0123456789+-"
WEIGHTED = list(ALL_CHARS) + list(".+-.+-") + list("<>^v_|") + list("+-")

EXAMPLES = [
    "2 6\n6>--v.\n.^--_@\n",
    "2 6\n5>--v.\n.^--_@\n",
    "2 6\n.>--v.\n.^--?@\n",
    "1 1\n.\n",
    "1 1\n@\n",
    "1 3\n-_@\n",
    "1 18\n++++++++++++++++_@\n",
    "1 5\n9+.-@\n",
    "3 3\n0v.\n.+|\n.-@\n",
]


@st.composite
def _grid(draw):
    R = draw(st.integers(1, 20))
    C = draw(st.integers(1, 20))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        alpha = list(ALL_CHARS)
    elif mode == 1:
        alpha = WEIGHTED
    elif mode == 2:
        alpha = list(REGION_CHARS) * 3 + list("<>^v_|@")
    else:
        alpha = list(REGION_CHARS) + list("<>^v_|") * 2 + ["@", "?"]
    rows = []
    for _ in range(R):
        rows.append(draw(st.lists(st.sampled_from(alpha), min_size=C, max_size=C)))
    if draw(st.integers(0, 9)) < 8:
        rows[0][0] = draw(st.sampled_from(list(REGION_CHARS)))
    lines = ["%d %d" % (R, C)] + ["".join(r) for r in rows]
    return "\n".join(lines) + "\n"


def inputs():
    return _grid()
