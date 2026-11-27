# MASK_UNREACHABLE
from hypothesis import strategies as st

LINES = [
    [(0,0),(0,1),(0,2)],[(1,0),(1,1),(1,2)],[(2,0),(2,1),(2,2)],
    [(0,0),(1,0),(2,0)],[(0,1),(1,1),(2,1)],[(0,2),(1,2),(2,2)],
    [(0,0),(1,1),(2,2)],[(0,2),(1,1),(2,0)],
]

def fmt(grid, bs):
    s = "\n".join(" ".join(map(str, r)) for r in grid) + "\n"
    s += str(len(bs)) + "\n"
    s += "".join(str(b) + "\n" for b in bs)
    return s

EXAMPLES = [
    "84 97 66\n79 89 11\n61 59 7\n7\n89\n7\n87\n79\n24\n84\n30\n",
    "41 7 46\n26 89 2\n78 92 8\n5\n6\n45\n16\n57\n17\n",
    "60 88 34\n92 41 43\n65 73 48\n10\n60\n43\n88\n11\n48\n73\n65\n41\n92\n34\n",
    "1 2 3\n4 5 6\n7 8 9\n1\n5\n",
    "1 2 3\n4 5 6\n7 8 9\n3\n3\n5\n7\n",
    "1 2 3\n4 5 6\n7 8 9\n3\n2\n5\n8\n",
    "100 99 98\n97 96 95\n94 93 92\n4\n100\n99\n97\n92\n",
    "1 2 3\n4 5 6\n7 8 9\n10\n1\n2\n4\n6\n8\n9\n100\n50\n51\n52\n",
]

@st.composite
def _inp(draw):
    vals = draw(st.lists(st.integers(1, 100), min_size=9, max_size=9, unique=True))
    grid = [vals[0:3], vals[3:6], vals[6:9]]
    n = draw(st.integers(1, 10))
    bs = []
    if n >= 3 and draw(st.booleans()):
        line = draw(st.sampled_from(LINES))
        bs = [grid[i][j] for i, j in line]
    rest = n - len(bs)
    pool = draw(st.permutations(list(range(1, 101))))
    # mix grid and non-grid values
    prefer_grid = draw(st.booleans())
    cand = []
    if prefer_grid:
        cand = [v for v in vals if v not in bs] + [v for v in pool if v not in vals]
        gperm = draw(st.permutations([v for v in vals if v not in bs]))
        cand = list(gperm) + [v for v in pool if v not in vals]
    else:
        cand = [v for v in pool if v not in bs]
    for v in cand:
        if rest == 0:
            break
        if v not in bs:
            bs.append(v)
            rest -= 1
    bs = draw(st.permutations(bs))
    return fmt(grid, list(bs))

def inputs():
    return _inp()
