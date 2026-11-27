# MASK_UNREACHABLE
from hypothesis import strategies as st

CH = "@#*"


def _fmt(datasets):
    out = []
    for g in datasets:
        out.append("%d %d" % (len(g), len(g[0])))
        out.extend(g)
    out.append("0 0")
    return "\n".join(out) + "\n"


SAMPLE = """10 10
####*****@
@#@@@@#*#*
@##***@@@*
#****#*@**
##@*#@@*##
*@@@@*@@@#
***#@*@##*
*@@@*@@##@
*@*#*@##**
@****#@@#@
0 0
"""

EXAMPLES = [
    SAMPLE,
    "1 1\n@\n0 0\n",
    "1 5\n@#*@#\n0 0\n",
    "5 1\n*\n*\n#\n*\n*\n0 0\n",
    "3 3\n@@@\n@@@\n@@@\n0 0\n",
    "4 4\n@#@#\n#@#@\n@#@#\n#@#@\n0 0\n",
    _fmt([["".join(CH[(i + j) % 3] for j in range(20)) for i in range(20)]]),
    "2 2\n@@\n##\n3 3\n*#*\n#*#\n*#*\n1 1\n#\n0 0\n",
    _fmt([["@" * 20 for _ in range(20)], ["#*" * 10 for _ in range(10)]]),
]


@st.composite
def _grid(draw):
    h = draw(st.integers(1, 20))
    w = draw(st.integers(1, min(20, 400 // h)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        alpha = CH
    elif mode == 1:
        alpha = draw(st.sampled_from(["@", "#", "*"]))
    else:
        alpha = draw(st.sampled_from(["@#", "#*", "@*", CH]))
    rows = []
    for _ in range(h):
        if mode == 3:
            # blocky: runs of same char
            row = ""
            while len(row) < w:
                c = draw(st.sampled_from(alpha))
                k = draw(st.integers(1, w))
                row += c * k
            rows.append(row[:w])
        else:
            rows.append("".join(draw(st.lists(st.sampled_from(alpha), min_size=w, max_size=w))))
    return rows


@st.composite
def _inputs(draw):
    n = draw(st.integers(1, 5))
    ds = [draw(_grid()) for _ in range(n)]
    return _fmt(ds)


def inputs():
    return _inputs()
