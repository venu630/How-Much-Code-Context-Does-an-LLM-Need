# MASK_UNREACHABLE
from hypothesis import strategies as st

S1 = """2 4
0 9 9 9 9 9 9 9 9 9
9 0 9 9 9 9 9 9 9 9
9 9 0 9 9 9 9 9 9 9
9 9 9 0 9 9 9 9 9 9
9 9 9 9 0 9 9 9 9 2
9 9 9 9 9 0 9 9 9 9
9 9 9 9 9 9 0 9 9 9
9 9 9 9 9 9 9 0 9 9
9 9 9 9 2 9 9 9 0 9
9 2 9 9 9 9 9 9 9 0
-1 -1 -1 -1
8 1 1 8
"""

def _cost_text(f):
    return "\n".join(" ".join(str(0 if i == j else f(i, j)) for j in range(10)) for i in range(10))

S2 = "5 5\n" + _cost_text(lambda i, j: 999) + "\n" + "\n".join(["1 1 1 1 1"] * 5) + "\n"

S3 = """3 5
0 4 3 6 2 7 2 5 3 3
4 0 5 3 7 5 3 7 2 7
5 7 0 7 2 9 3 2 9 1
3 6 2 0 2 4 6 4 2 3
3 5 7 4 0 6 9 7 6 7
9 8 5 2 2 0 4 7 6 5
5 4 6 3 2 3 0 5 4 3
3 6 2 3 4 2 4 0 8 9
4 6 5 4 3 5 3 2 0 8
2 1 3 4 5 7 8 6 4 0
3 5 2 6 1
2 5 3 2 1
6 9 2 5 6
"""

E4 = "1 1\n" + _cost_text(lambda i, j: 1) + "\n7\n"
E5 = "200 1\n" + _cost_text(lambda i, j: (i * 7 + j * 13) % 1000 + 1) + "\n" + "\n".join(str((k % 11) - 1) if k % 11 != 2 or True else "1" for k in range(200)) + "\n"
E6 = "1 200\n" + _cost_text(lambda i, j: 1000) + "\n" + " ".join(str(k % 10) for k in range(200)) + "\n"
E7 = "3 3\n" + _cost_text(lambda i, j: 1000 if j != i + 1 else 1) + "\n-1 -1 -1\n-1 0 -1\n-1 -1 -1\n"

EXAMPLES = [S1, S2, S3, E4, E5, E6, E7]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        H = draw(st.integers(1, 3))
        W = draw(st.integers(1, 3))
    elif mode == 1:
        H = draw(st.integers(1, 200))
        W = draw(st.integers(1, max(1, 2000 // H)))
    else:
        H = draw(st.integers(1, 30))
        W = draw(st.integers(1, 30))
    cmode = draw(st.integers(0, 2))
    if cmode == 0:
        cv = st.integers(1, 1000)
    elif cmode == 1:
        cv = st.integers(1, 9)
    else:
        cv = st.sampled_from([1, 2, 1000, 1000, 1000, 999])
    rows = []
    for i in range(10):
        row = []
        for j in range(10):
            row.append(0 if i == j else draw(cv))
        rows.append(row)
    amode = draw(st.integers(0, 2))
    if amode == 0:
        av = st.integers(-1, 9)
    elif amode == 1:
        av = st.sampled_from([-1, -1, -1, -1, 0, 5, 9])
    else:
        av = st.integers(0, 9)
    grid = [[draw(av) for _ in range(W)] for _ in range(H)]
    if all(x == -1 for r in grid for x in r):
        ri = draw(st.integers(0, H - 1))
        ci = draw(st.integers(0, W - 1))
        grid[ri][ci] = draw(st.integers(0, 9))
    out = [f"{H} {W}"]
    out += [" ".join(map(str, r)) for r in rows]
    out += [" ".join(map(str, r)) for r in grid]
    return "\n".join(out) + "\n"


def inputs():
    return _gen()
