import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "4 3\n-1 0 3\n0 0 3\n1 0 2\n1 1 40\n",
    "10 5\n-879 981 26\n890 -406 81\n512 859 97\n362 -955 25\n128 553 17\n-885 763 2\n449 310 57\n-656 -204 11\n-270 76 40\n184 170 16\n",
    "1 1\n0 0 1\n",
    "2 2\n-1000 -1000 100\n1000 1000 100\n",
    "2 1\n5 5 1\n-5 -5 100\n",
    "3 3\n-1000 1000 1\n1000 1000 1\n0 -1000 100\n",
    "6 6\n0 0 1\n1 0 1\n0 1 1\n1 1 1\n2 2 1\n-1 -1 1\n",
    "16 8\n-1000 -1000 100\n1000 -1000 100\n-1000 1000 100\n1000 1000 100\n0 0 1\n10 10 2\n-500 300 50\n400 -700 7\n123 456 99\n-789 12 3\n999 -999 64\n-999 999 33\n0 1000 17\n1000 0 81\n-1000 0 5\n0 -1000 42\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=16))
    mode = draw(st.sampled_from(["wide", "small", "extreme"]))
    if mode == "wide":
        coord = st.integers(min_value=-1000, max_value=1000)
    elif mode == "small":
        coord = st.integers(min_value=-5, max_value=5)
    else:
        coord = st.sampled_from([-1000, -999, 0, 999, 1000])
    pts = draw(
        st.lists(
            st.tuples(coord, coord),
            min_size=1,
            max_size=n,
            unique=True,
        )
    )
    n = len(pts)
    k = draw(st.integers(min_value=1, max_value=n))
    cmode = draw(st.sampled_from(["any", "one", "max", "few"]))
    if cmode == "any":
        cs = st.integers(min_value=1, max_value=100)
    elif cmode == "one":
        cs = st.just(1)
    elif cmode == "max":
        cs = st.just(100)
    else:
        cs = st.sampled_from([1, 2, 50, 100])
    lines = ["%d %d" % (n, k)]
    for (x, y) in pts:
        c = draw(cs)
        lines.append("%d %d %d" % (x, y, c))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
