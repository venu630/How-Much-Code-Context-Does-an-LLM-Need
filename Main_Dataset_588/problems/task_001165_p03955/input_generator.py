from hypothesis import strategies as st

def fmt(n, grid):
    return str(n) + "\n" + "\n".join(" ".join(map(str, r)) for r in grid) + "\n"

def build(n, even_perm, odd_perm, flips):
    grid = [[0] * n for _ in range(3)]
    ei = oi = 0
    for j in range(n):
        if j % 2 == 0:
            b = even_perm[ei]; ei += 1
        else:
            b = odd_perm[oi]; oi += 1
        vals = [3 * b + 1, 3 * b + 2, 3 * b + 3]
        if flips[j]:
            vals = vals[::-1]
        for i in range(3):
            grid[i][j] = vals[i]
    return grid

@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=5, max_value=60))
    mode = draw(st.sampled_from(["clean", "clean", "clean", "colswap", "anyswap", "random"]))
    if mode == "random":
        perm = draw(st.permutations(list(range(1, 3 * n + 1))))
        grid = [list(perm[i * n:(i + 1) * n]) for i in range(3)]
        return fmt(n, grid)
    evens = [b for b in range(n) if b % 2 == 0]
    odds = [b for b in range(n) if b % 2 == 1]
    ep = draw(st.permutations(evens))
    op = draw(st.permutations(odds))
    flips = draw(st.lists(st.booleans(), min_size=n, max_size=n))
    grid = build(n, list(ep), list(op), flips)
    if mode == "colswap":
        j = draw(st.integers(0, n - 1))
        r1, r2 = draw(st.sampled_from([(0, 1), (1, 2)]))
        grid[r1][j], grid[r2][j] = grid[r2][j], grid[r1][j]
    elif mode == "anyswap":
        i1 = draw(st.integers(0, 2)); j1 = draw(st.integers(0, n - 1))
        i2 = draw(st.integers(0, 2)); j2 = draw(st.integers(0, n - 1))
        grid[i1][j1], grid[i2][j2] = grid[i2][j2], grid[i1][j1]
    return fmt(n, grid)

def inputs():
    return _gen()

EXAMPLES = [
    "5\n9 6 15 12 1\n8 5 14 11 2\n7 4 13 10 3\n",
    "5\n1 2 3 4 5\n6 7 8 9 10\n11 12 13 14 15\n",
    "5\n1 4 7 10 13\n2 5 8 11 14\n3 6 9 12 15\n",
    "6\n15 10 3 4 9 16\n14 11 2 5 8 17\n13 12 1 6 7 18\n",
    "7\n21 12 1 16 13 6 7\n20 11 2 17 14 5 8\n19 10 3 18 15 4 9\n",
    "5\n2 4 7 10 13\n1 5 8 11 14\n3 6 9 12 15\n",
    "5\n7 4 1 10 13\n8 5 2 11 14\n9 6 3 12 15\n",
    fmt(60, [[3 * j + 1 for j in range(60)], [3 * j + 2 for j in range(60)], [3 * j + 3 for j in range(60)]]),
    fmt(60, [[3 * j + 3 for j in range(60)], [3 * j + 2 for j in range(60)], [3 * j + 1 for j in range(60)]]),
]
