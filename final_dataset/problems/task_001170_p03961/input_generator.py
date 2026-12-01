import hypothesis.strategies as st

EXAMPLES = [
    "4\n0 2 3 0\n",
    "3\n0 0 0\n",
    "5\n1 2 3 5 4\n",
    "1\n0\n",
    "10\n0 3 0 0 1 0 4 0 0 0\n",
    "1\n1\n",
    "2\n2 1\n",
    "2\n0 1\n",
    "6\n6 0 4 0 2 0\n",
    "8\n8 7 6 5 4 3 2 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 8), st.integers(1, 200)))
    perm = draw(st.permutations(list(range(1, n + 1))))
    mode = draw(st.sampled_from(["mixed", "allzero", "nozero", "fewzero", "manyzero"]))
    res = []
    for i in range(n):
        if mode == "allzero":
            keep = False
        elif mode == "nozero":
            keep = True
        elif mode == "fewzero":
            keep = draw(st.integers(0, 9)) != 0
        elif mode == "manyzero":
            keep = draw(st.integers(0, 9)) == 0
        else:
            keep = draw(st.booleans())
        res.append(perm[i] if keep else 0)
    return f"{n}\n{' '.join(map(str, res))}\n"


def inputs():
    return _gen()
