from hypothesis import strategies as st

MAXV = 2 * 10**9

EXAMPLES = [
    "2020 2040\n",
    "4 5\n",
    "0 1\n",
    "1999999999 2000000000\n",
    "2018 2019\n",
    "2019 2020\n",
    "2017 2200\n",
    "0 300\n",
    "4037 4040\n",
]


@st.composite
def _small(draw):
    # if-branch: n = r-l+1 < 4038; keep the gap small so the O(n^2) loop stays fast
    d = draw(st.one_of(st.integers(1, 10), st.integers(1, 400)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        l = draw(st.integers(0, 5000))
    elif mode == 1:
        # values close to a multiple of 2019
        k = draw(st.integers(0, MAXV // 2019 - 1))
        l = max(0, k * 2019 + draw(st.integers(-400, 10)))
    elif mode == 2:
        l = MAXV - d - draw(st.integers(0, 100))
    else:
        l = draw(st.integers(0, MAXV - d))
    l = max(0, min(l, MAXV - d))
    return "%d %d\n" % (l, l + d)


def inputs():
    return _small()
