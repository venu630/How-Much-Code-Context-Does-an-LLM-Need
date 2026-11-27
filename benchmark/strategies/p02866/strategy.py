from hypothesis import strategies as st

EXAMPLES = [
    "4\n0 1 1 2\n",
    "4\n1 1 1 1\n",
    "7\n0 3 2 1 2 2 1\n",
    "1\n0\n",
    "2\n0 1\n",
    "3\n0 2 2\n",
    "3\n0 1 0\n",
    "5\n0 1 2 3 4\n",
    "6\n0 1 1 3 3 2\n",
    "200\n0 " + " ".join(str(1 + (i % 5)) for i in range(199)) + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["layered", "layered", "layered", "random", "badfirst", "extrazero", "gap"]))
    if n == 1:
        d = [draw(st.integers(min_value=0, max_value=0))]
        return "1\n" + " ".join(map(str, d)) + "\n"
    rest = n - 1
    if mode in ("layered", "gap", "extrazero", "badfirst"):
        k = draw(st.integers(min_value=1, max_value=min(rest, n - 1)))
        # ensure each level 1..k appears at least once
        others = list(range(1, k + 1))
        for _ in range(rest - k):
            others.append(draw(st.integers(min_value=1, max_value=k)))
        perm = draw(st.permutations(others))
        others = list(perm)
        if mode == "gap" and k >= 2:
            lvl = draw(st.integers(min_value=1, max_value=k - 1))
            others = [x if x != lvl else lvl + 1 for x in others]
        d = [0] + others
        if mode == "extrazero":
            pos = draw(st.integers(min_value=1, max_value=n - 1))
            d[pos] = 0
        if mode == "badfirst":
            d[0] = draw(st.integers(min_value=1, max_value=n - 1))
    else:
        others = draw(st.lists(st.integers(min_value=1, max_value=n - 1), min_size=rest, max_size=rest))
        d = [0] + others
    return str(n) + "\n" + " ".join(map(str, d)) + "\n"


def inputs():
    return _gen()
