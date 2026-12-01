from hypothesis import strategies as st

EXAMPLES = [
    "1 5 2\n1 5 2\n",
    "9 9 9\n9 9 9\n",
    "6 6 7\n6 6 7\n",
    "1 5 2\n2 5 1\n",
    "1 1 1\n1 2 3\n",
    "1 2 3\n1 1 1\n",
    "6 6 7\n7 7 6\n",
    "1 2 1\n3 4 3\n",
    "9 1 9\n9 9 1\n",
]


@st.composite
def _gen(draw):
    digit = st.integers(min_value=1, max_value=9)
    a, b, c = draw(digit), draw(digit), draw(digit)
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        x, y, z = a, b, c
    elif mode == 1:
        # consistent relabeling via a permutation of digits
        perm = draw(st.permutations(list(range(1, 10))))
        x, y, z = perm[a - 1], perm[b - 1], perm[c - 1]
    else:
        x, y, z = draw(digit), draw(digit), draw(digit)
    return f"{a} {b} {c}\n{x} {y} {z}\n"


def inputs():
    return _gen()
