from hypothesis import strategies as st

EXAMPLES = [
    "3\n1 3\n2 5\n1 9\n",
    "5\n2 2\n2 2\n2 2\n2 2\n2 2\n",
    "22\n93 6440\n78 6647\n862 11\n8306 9689\n798 99\n801 521\n188 206\n6079 971\n4559 209\n50 94\n92 6270\n5403 560\n803 83\n1855 99\n42 504\n75 484\n629 11\n92 122\n3359 37\n28 16\n648 14\n11 269\n",
    "2\n1 1\n1000000000 1000000000\n",
    "2\n1 1000000000\n1 1000000000\n",
    "2\n5 5\n5 5\n",
    "4\n1 1000000000\n1 1000000000\n500000000 500000001\n2 999999999\n",
    "6\n1 2\n3 4\n5 6\n7 8\n9 10\n11 12\n",
    "30\n" + "".join(f"{i*37 % 101 + 1} {i*53 % 97 + 1}\n" for i in range(30)),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=40))
    mode = draw(st.integers(min_value=0, max_value=3))
    if mode == 0:
        hi = 10
    elif mode == 1:
        hi = 100
    elif mode == 2:
        hi = 10 ** 9
    else:
        hi = draw(st.integers(min_value=1, max_value=10 ** 9))
    clustered = draw(st.booleans())
    if clustered:
        centers = draw(st.lists(st.integers(1, 10 ** 9), min_size=1, max_size=4))
        spread = draw(st.integers(0, 1000))

        def val():
            c = draw(st.sampled_from(centers))
            v = c + draw(st.integers(-spread, spread))
            return min(max(v, 1), 10 ** 9)
    else:
        def val():
            return draw(st.integers(1, hi))
    lines = [str(n)]
    for _ in range(n):
        x = val()
        y = x if draw(st.integers(0, 9)) == 0 else val()
        lines.append(f"{x} {y}")
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
