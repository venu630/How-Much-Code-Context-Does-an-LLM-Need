from hypothesis import strategies as st

EXAMPLES = [
    "2 2\n10\n01\n10\n01\n",
    "2 2\n11\n11\n11\n11\n",
    "3 4\n111\n111\n1111\n1111\n",
    "3 4\n000\n101\n1111\n0010\n",
    "9 13\n111100001\n010101011\n0000000000000\n1010111111101\n",
    "1 1\n0\n0\n0\n0\n",
    "1 1\n1\n1\n1\n1\n",
    "1 1\n1\n0\n0\n1\n",
    "17 21\n11001010101011101\n11001010011010111\n111010101110101111100\n011010110110101000111\n",
    "150 150\n" + "1" * 150 + "\n" + "01" * 75 + "\n" + "10" * 75 + "\n" + "1" * 150 + "\n",
]


def _bits(n, mode):
    if mode == "zero":
        return st.just("0" * n)
    if mode == "one":
        return st.just("1" * n)
    if mode == "sparse":
        return st.lists(st.sampled_from("0000001"), min_size=n, max_size=n).map("".join)
    if mode == "dense":
        return st.lists(st.sampled_from("0111111"), min_size=n, max_size=n).map("".join)
    return st.lists(st.sampled_from("01"), min_size=n, max_size=n).map("".join)


@st.composite
def _gen(draw):
    big = draw(st.booleans())
    hi = 150 if big else 8
    n = draw(st.integers(1, hi))
    m = draw(st.integers(1, hi))
    modes = ["zero", "one", "sparse", "dense", "rand", "rand", "rand"]
    strs = []
    for L in (n, n, m, m):
        mode = draw(st.sampled_from(modes))
        strs.append(draw(_bits(L, mode)))
    return "%d %d\n%s\n%s\n%s\n%s\n" % (n, m, strs[0], strs[1], strs[2], strs[3])


def inputs():
    return _gen()
