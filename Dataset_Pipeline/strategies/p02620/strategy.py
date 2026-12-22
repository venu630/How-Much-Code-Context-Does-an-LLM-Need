import hypothesis.strategies as st

SAMPLE = """5
86 90 69 51 2 96 71 47 88 34 45 46 89 34 31 38 97 84 41 80 14 4 50 83 7 82
19771 12979 18912 10432 10544 12928 13403 3047 10527 9740 8100 92 2856 14730 1396 15905 6534 4650 11469 3628 8433 2994 10899 16396 18355 11424
6674 17707 13855 16407 12232 2886 11908 1705 5000 1537 10440 10711 4917 10770 17272 15364 19277 18094 3929 3705 7169 6159 18683 15410 9092 4570
6878 4239 19925 1799 375 9563 3445 5658 19857 11401 6997 6498 19933 3848 2426 2146 19745 16880 17773 18359 3921 14172 16730 11157 5439 256
8633 15862 15303 10749 18499 7792 10317 5901 9395 11433 3514 3959 5202 19850 19469 9790 5653 784 18500 10552 17975 16615 7852 197 8471 7452
19855 17918 7990 10572 4333 438 9140 9104 12622 4985 12319 4028 19922 12132 16259 17476 2976 547 19195 19830 16285 4806 4471 9457 2864 2192
1
17
13
14
13
5
1 7
4 11
3 4
5 24
4 19
"""

Z26 = " ".join(["0"] * 26)
H26 = " ".join(["100"] * 26)
S26 = " ".join(["20000"] * 26)
SEQ26 = " ".join(str(i) for i in range(1, 27))

EXAMPLES = [
    SAMPLE,
    "1\n" + Z26 + "\n" + Z26 + "\n1\n1\n1 2\n",
    "1\n" + H26 + "\n" + S26 + "\n26\n2\n1 1\n1 26\n",
    "3\n" + H26 + "\n" + S26 + "\n" + Z26 + "\n" + SEQ26 + "\n1\n1\n1\n3\n2 5\n2 1\n3 26\n",
    "4\n" + SEQ26 + "\n" + SEQ26 + "\n" + SEQ26 + "\n" + SEQ26 + "\n" + SEQ26 + "\n26\n25\n26\n25\n4\n1 1\n4 1\n2 1\n3 1\n",
    "2\n" + H26 + "\n" + Z26 + "\n" + S26 + "\n13\n13\n3\n1 14\n2 14\n1 13\n",
]


@st.composite
def _gen(draw):
    D = draw(st.integers(min_value=1, max_value=30))
    c = draw(st.lists(st.integers(0, 100), min_size=26, max_size=26))
    srows = [draw(st.lists(st.integers(0, 20000), min_size=26, max_size=26)) for _ in range(D)]
    same = draw(st.booleans())
    if same:
        x = draw(st.integers(1, 26))
        t = [x] * D
    else:
        t = draw(st.lists(st.integers(1, 26), min_size=D, max_size=D))
    M = draw(st.integers(min_value=1, max_value=40))
    cur = list(t)
    qs = []
    for _ in range(M):
        d = draw(st.integers(1, D))
        q = draw(st.integers(1, 25))
        if q >= cur[d - 1]:
            q += 1
        cur[d - 1] = q
        qs.append((d, q))
    lines = [str(D), " ".join(map(str, c))]
    for r in srows:
        lines.append(" ".join(map(str, r)))
    for x in t:
        lines.append(str(x))
    lines.append(str(M))
    for d, q in qs:
        lines.append("%d %d" % (d, q))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
