import string
from hypothesis import strategies as st

EXAMPLES = [
    "2\nab\nca\n",
    "4\naaaa\naaaa\naaaa\naaaa\n",
    "5\nabcde\nfghij\nklmno\npqrst\nuvwxy\n",
    "1\nz\n",
    "2\nab\nba\n",
    "3\nabc\nbde\ncef\n",
    "3\ncab\nedb\nfec\n",
    "6\n" + "".join(("ab" * 3)[i % 2:i % 2 + 6] + "\n" for i in range(6)),
    "40\n" + ("a" * 40 + "\n") * 40,
    "100\n" + "".join("".join(string.ascii_lowercase[(i * 7 + j * 3) % 26] for j in range(100)) + "\n" for i in range(100)),
]


@st.composite
def _grid(draw):
    n = draw(st.integers(min_value=1, max_value=40))
    k = draw(st.sampled_from([1, 2, 2, 3, 26]))
    alpha = string.ascii_lowercase[:k]
    mode = draw(st.sampled_from(["random", "sym", "sym", "sym_perturb", "const"]))
    letter = st.sampled_from(alpha)
    if mode == "const":
        c = draw(letter)
        rows = [c * n for _ in range(n)]
    elif mode == "random":
        rows = ["".join(draw(st.lists(letter, min_size=n, max_size=n))) for _ in range(n)]
    else:
        tri = draw(st.lists(letter, min_size=n * (n + 1) // 2, max_size=n * (n + 1) // 2))
        T = [[None] * n for _ in range(n)]
        idx = 0
        for i in range(n):
            for j in range(i, n):
                T[i][j] = tri[idx]
                T[j][i] = tri[idx]
                idx += 1
        zu = draw(st.integers(min_value=0, max_value=n - 1))
        S = [[None] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                S[i][(j + zu) % n] = T[i][j]
        if mode == "sym_perturb":
            r = draw(st.integers(min_value=0, max_value=n - 1))
            c = draw(st.integers(min_value=0, max_value=n - 1))
            S[r][c] = draw(st.sampled_from(string.ascii_lowercase))
        rows = ["".join(row) for row in S]
    return str(n) + "\n" + "".join(r + "\n" for r in rows)


def inputs():
    return _grid()
