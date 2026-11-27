from hypothesis import strategies as st

# The reference program actually reads "N K" followed by K term lines of the
# form "d c v1 ... vd" (d = degree, c = coefficient, then d variable indices;
# d = 0 is a constant term "0 c").  Positive terms of degree >= 3 are fed to
# ChooseGroup, which needs every multi-term group to contain a pair sharing a
# variable.  We guarantee this by drawing positive high-degree terms' variables
# from {1..m} with m = min(N, 5): any two i-subsets (i >= 3) of a set of size
# <= 5 intersect.

EXAMPLES = [
    "3 1\n3 2 1 2 3\n",
    "4 3\n4 1 1 2 3 4\n3 2 1 2 4\n3 -1 2 3 4\n",
    "5 4\n0 3\n5 2 1 2 3 4 5\n3 1 1 2 3\n3 1 3 4 5\n",
    "6 5\n1 2 6\n2 -3 5 6\n3 4 1 2 3\n4 -2 3 4 5 6\n6 -1 1 2 3 4 5 6\n",
    "1 1\n1 5 1\n",
    "2 2\n0 -4\n2 3 1 2\n",
    "5 6\n3 1 1 2 3\n3 2 2 3 4\n3 3 3 4 5\n4 1 1 2 3 4\n4 2 2 3 4 5\n5 1 1 2 3 4 5\n",
    "8 4\n8 -2 1 2 3 4 5 6 7 8\n5 3 1 2 3 4 5\n2 1 7 8\n1 -1 6\n",
]


@st.composite
def _term(draw, n):
    m = min(n, 5)
    kinds = ["const", "low"]
    if n >= 3:
        kinds += ["poshigh", "poshigh", "poshigh", "neghigh"]
    kind = draw(st.sampled_from(kinds))
    if kind == "const":
        c = draw(st.integers(-10, 10))
        return [0, c]
    if kind == "low":
        d = draw(st.integers(1, min(n, 2)))
        c = draw(st.integers(-10, 10))
        vs = draw(st.lists(st.integers(1, n), min_size=d, max_size=d, unique=True))
        return [d, c] + vs
    if kind == "poshigh":
        d = draw(st.integers(3, m))
        c = draw(st.integers(1, 10))
        vs = draw(st.lists(st.integers(1, m), min_size=d, max_size=d, unique=True))
        return [d, c] + vs
    # neghigh
    d = draw(st.integers(3, n))
    c = draw(st.integers(-10, 0))
    vs = draw(st.lists(st.integers(1, n), min_size=d, max_size=d, unique=True))
    return [d, c] + vs


@st.composite
def _case(draw):
    n = draw(st.one_of(st.integers(1, 10), st.integers(3, 6)))
    k = draw(st.integers(1, 10))
    terms = [draw(_term(n)) for _ in range(k)]
    lines = [f"{n} {k}"] + [" ".join(map(str, t)) for t in terms]
    return "\n".join(lines) + "\n"


def inputs():
    return _case()
