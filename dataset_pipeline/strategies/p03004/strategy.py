from hypothesis import strategies as st

EXAMPLES = [
    "2\n0 3 D\n3 0 L\n",
    "5\n-7 -10 U\n7 -6 U\n-8 7 D\n-3 3 D\n0 -6 R\n",
    "20\n6 -10 R\n-4 -9 U\n9 6 D\n-3 -2 R\n0 7 D\n4 5 D\n10 -10 U\n-1 -8 U\n10 -6 D\n8 -5 U\n6 4 D\n0 3 D\n7 9 R\n9 -4 R\n3 10 D\n1 9 U\n1 -6 U\n9 -8 R\n6 7 D\n7 -3 D\n",
    "1\n0 0 R\n",
    "1\n-100000000 100000000 U\n",
    "2\n-100000000 -100000000 R\n100000000 100000000 L\n",
    "3\n100000000 0 L\n-100000000 0 R\n0 100000000 D\n",
    "4\n5 5 U\n5 5 D\n5 5 L\n5 5 R\n",
    "3\n1 2 U\n3 -4 U\n-7 9 U\n",
    "4\n-100000000 -100000000 U\n100000000 100000000 D\n-100000000 100000000 R\n100000000 -100000000 L\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["small", "mid", "big"]))
    if mode == "small":
        lim = 10
    elif mode == "mid":
        lim = 10000
    else:
        lim = 10 ** 8
    coord = st.integers(min_value=-lim, max_value=lim)
    dirs = draw(st.sampled_from(["RLUD", "RL", "UD", "R", "U", "LD", "RU", "RLU"]))
    lines = [str(n)]
    for _ in range(n):
        x = draw(coord)
        y = draw(coord)
        d = draw(st.sampled_from(list(dirs)))
        lines.append(f"{x} {y} {d}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
