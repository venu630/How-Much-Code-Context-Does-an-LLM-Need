from hypothesis import strategies as st

EXAMPLES = [
    "5 100 90 80\n98\n40\n30\n21\n80\n",
    "8 100 90 80\n100\n100\n90\n90\n90\n80\n80\n80\n",
    "8 1000 800 100\n300\n333\n400\n444\n500\n555\n600\n666\n",
    "3 3 2 1\n1\n1\n1\n",
    "3 1000 999 998\n1000\n1000\n1000\n",
    "8 1000 999 998\n1\n1\n1\n1\n1\n1\n1\n1\n",
    "4 3 2 1\n1000\n1000\n1000\n1000\n",
    "6 500 300 100\n250\n250\n150\n150\n50\n50\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(3, 8))
    vals = draw(st.lists(st.integers(1, 1000), min_size=3, max_size=3, unique=True))
    vals.sort(reverse=True)
    a, b, c = vals
    mode = draw(st.integers(0, 2))
    if mode == 0:
        ls = draw(st.lists(st.integers(1, 1000), min_size=n, max_size=n))
    elif mode == 1:
        ls = draw(st.lists(st.integers(1, 20), min_size=n, max_size=n))
    else:
        ls = draw(st.lists(st.sampled_from([a, b, c, max(1, a // 2), max(1, b // 2), max(1, c // 2)]),
                           min_size=n, max_size=n))
    return f"{n} {a} {b} {c}\n" + "".join(f"{x}\n" for x in ls)


def inputs():
    return _gen()
