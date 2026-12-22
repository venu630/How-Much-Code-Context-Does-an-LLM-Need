from hypothesis import strategies as st

VERDICTS = ["AC", "WA", "TLE", "RE"]


def _fmt(lst):
    return str(len(lst)) + "\n" + "".join(s + "\n" for s in lst)


EXAMPLES = [
    "6\nAC\nTLE\nAC\nAC\nWA\nTLE\n",
    "10\nAC\nAC\nAC\nAC\nAC\nAC\nAC\nAC\nAC\nAC\n",
    "1\nAC\n",
    "1\nWA\n",
    "1\nTLE\n",
    "1\nRE\n",
    "4\nRE\nTLE\nWA\nAC\n",
    _fmt([VERDICTS[i % 4] for i in range(200)]),
    _fmt(["RE"] * 200),
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        # small input, any verdicts
        n = draw(st.integers(1, 10))
        lst = draw(st.lists(st.sampled_from(VERDICTS), min_size=n, max_size=n))
    elif mode == 1:
        # larger input, any verdicts
        n = draw(st.integers(1, 200))
        lst = draw(st.lists(st.sampled_from(VERDICTS), min_size=n, max_size=n))
    elif mode == 2:
        # every verdict repeated
        n = draw(st.integers(1, 200))
        lst = [draw(st.sampled_from(VERDICTS))] * n
    else:
        # verdicts drawn from a random subset of the four
        sub = draw(st.lists(st.sampled_from(VERDICTS), min_size=1, max_size=4, unique=True))
        n = draw(st.integers(1, 200))
        lst = draw(st.lists(st.sampled_from(sub), min_size=n, max_size=n))
    return _fmt(lst)


def inputs():
    return _gen()
