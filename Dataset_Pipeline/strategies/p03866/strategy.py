import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "-2 -2 2 2\n1\n0 0 1\n",
    "-2 0 2 0\n2\n-1 0 2\n1 0 2\n",
    "4 -2 -2 4\n3\n0 0 2\n4 0 1\n0 4 1\n",
    "-1000000000 -1000000000 1000000000 1000000000\n1\n0 0 1000000000\n",
    "0 0 1 0\n1\n1000000000 1000000000 1\n",
    "-1000000000 1000000000 1000000000 -1000000000\n3\n-1000000000 -1000000000 1\n1000000000 1000000000 1000000000\n0 0 5\n",
    "0 0 100 0\n5\n10 0 3\n20 0 3\n30 0 3\n40 0 3\n50 0 3\n",
    "0 0 10 10\n4\n5 5 1\n5 5 2\n5 5 3\n5 5 100\n",
    "0 0 200 0\n" + str(200) + "\n" + "".join(f"{i} {(i*37)%11 - 5} {1 + (i*13)%4}\n" for i in range(200)),
]


@st.composite
def _gen(draw):
    mode = draw(st.sampled_from(["small", "medium", "large"]))
    if mode == "small":
        C = 20
        R = 10
    elif mode == "medium":
        C = 1000
        R = 500
    else:
        C = 10**9
        R = 10**9
    coord = st.integers(-C, C)
    xs, ys = draw(coord), draw(coord)
    xt, yt = draw(coord), draw(coord)
    if (xs, ys) == (xt, yt):
        if xt < C:
            xt += 1
        else:
            xt -= 1
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 40), st.integers(1, 150)))
    lines = [f"{xs} {ys} {xt} {yt}", str(n)]
    for _ in range(n):
        x, y = draw(coord), draw(coord)
        r = draw(st.integers(1, R))
        lines.append(f"{x} {y} {r}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
