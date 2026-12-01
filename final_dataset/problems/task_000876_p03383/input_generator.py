import string
from hypothesis import strategies as st

SAMPLE3 = """12 12
bimonigaloaf
faurwlkbleht
dexwimqxzxbb
lxdgyoifcxid
ydxiliocfdgx
nfoabgilamoi
ibxbdqmzxxwe
pqirylfrcrnf
wtehfkllbura
yfrnpflcrirq
wvcclwgiubrk
lkbrwgwuiccv
"""

EXAMPLES = [
    "2 3\narc\nrac\n",
    "3 7\natcoder\nregular\ncontest\n",
    SAMPLE3,
    "1 1\na\n",
    "1 5\nabcba\n",
    "2 2\nab\nba\n",
    "2 2\nab\nab\n",
    "3 3\naba\nbcb\naba\n",
    "4 4\nabcd\nefgh\nhgfe\ndcba\n",
    "3 2\nab\ncc\nba\n",
]


def fmt(h, w, grid):
    return "%d %d\n" % (h, w) + "".join("".join(r) + "\n" for r in grid)


@st.composite
def random_grid(draw):
    h = draw(st.integers(2, 8))
    w = draw(st.integers(2, 8))
    k = draw(st.integers(1, 26))
    alpha = string.ascii_lowercase[:k]
    grid = [[draw(st.sampled_from(alpha)) for _ in range(w)] for _ in range(h)]
    return fmt(h, w, grid)


@st.composite
def sym_grid(draw):
    h = draw(st.integers(2, 10))
    w = draw(st.integers(2, 10))
    k = draw(st.integers(1, 26))
    alpha = string.ascii_lowercase[:k]
    grid = [[None] * w for _ in range(h)]
    for i in range(h):
        for j in range(w):
            if grid[i][j] is None:
                c = draw(st.sampled_from(alpha))
                grid[i][j] = c
                grid[h - 1 - i][w - 1 - j] = c
    rp = draw(st.permutations(list(range(h))))
    cp = draw(st.permutations(list(range(w))))
    g2 = [[grid[rp[i]][cp[j]] for j in range(w)] for i in range(h)]
    if draw(st.booleans()) and h <= 8 and w <= 8:
        # mutate one cell, likely making it NO
        i = draw(st.integers(0, h - 1))
        j = draw(st.integers(0, w - 1))
        g2[i][j] = draw(st.sampled_from(string.ascii_lowercase[:max(k, 2)]))
    return fmt(h, w, g2)


@st.composite
def one_row(draw):
    w = draw(st.integers(1, 12))
    k = draw(st.integers(1, 26))
    alpha = string.ascii_lowercase[:k]
    s = [draw(st.sampled_from(alpha)) for _ in range(w)]
    return fmt(1, w, [s])


def inputs():
    return st.one_of(random_grid(), sym_grid(), sym_grid(), one_row())
