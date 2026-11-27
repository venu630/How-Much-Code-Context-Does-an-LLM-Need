# MASK_UNREACHABLE
from hypothesis import strategies as st


def _level(mask):
    c = ['#' if (mask >> j) & 1 else '.' for j in range(4)]
    return c[0] + c[1] + "\n" + c[2] + c[3] + "\n"


def _cluster(mask):
    c = ['#' if (mask >> j) & 1 else '.' for j in range(8)]
    return "".join(c[2 * k] + c[2 * k + 1] + "\n" for k in range(4))


def _dataset(levels, clusters):
    s = "%d %d\n" % (len(levels), len(clusters))
    for m in levels:
        s += _level(m)
    for m in clusters:
        s += _cluster(m)
    return s


SAMPLE = """1 1
##
#.
..
..
#.
..
1 1
.#
#.
#.
..
..
.#
2 2
##
#.
##
#.
..
.#
##
#.
#.
..
#.
..
1 3
#.
..
##
##
##
##
##
##
##
##
##
##
##
##
10 3
##
#.
##
#.
##
.#
##
.#
#.
##
#.
##
.#
##
.#
##
.#
#.
.#
#.
#.
.#
#.
.#
#.
..
#.
..
#.
..
#.
..
10 3
##
.#
##
..
##
#.
.#
..
##
.#
.#
##
.#
##
#.
##
##
.#
..
.#
#.
#.
.#
#.
#.
#.
#.
..
..
..
..
.#
0 0
"""

EXAMPLES = [
    SAMPLE,
    _dataset([1], [1]) + "0 0\n",
    _dataset([14], [255, 255, 255]) + "0 0\n",
    _dataset([7] * 10, [8, 128, 136]) + "0 0\n",
    _dataset([1, 2, 4, 8, 3, 5, 6, 9, 10, 12], [255, 15, 240]) + "0 0\n",
    _dataset([6], [9]) + _dataset([9], [6]) + _dataset([14, 13], [17, 34, 68]) + "0 0\n",
    _dataset([11] * 10, [240]) + "0 0\n",
]


@st.composite
def _ds(draw):
    h = draw(st.integers(1, 10))
    n = draw(st.integers(1, 3))
    levels = draw(st.lists(st.integers(1, 14), min_size=h, max_size=h))
    clusters = draw(st.lists(
        st.one_of(st.integers(1, 255), st.sampled_from([1, 2, 4, 8, 15, 240, 255, 17, 136, 3, 12])),
        min_size=n, max_size=n))
    return _dataset(levels, clusters)


@st.composite
def _inputs(draw):
    k = draw(st.integers(1, 5))
    parts = [draw(_ds()) for _ in range(k)]
    return "".join(parts) + "0 0\n"


def inputs():
    return _inputs()
