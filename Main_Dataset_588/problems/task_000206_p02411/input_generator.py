import hypothesis.strategies as st

EXAMPLES = [
    "40 42 -1\n20 30 -1\n0 2 -1\n-1 -1 -1\n",
    "50 50 100\n-1 -1 -1\n",
    "40 40 -1\n39 40 -1\n35 30 -1\n34 30 -1\n25 25 -1\n24 25 -1\n-1 -1 -1\n",
    "15 15 50\n15 15 49\n15 14 100\n29 20 50\n29 20 -1\n0 0 0\n-1 -1 -1\n",
    "-1 50 100\n50 -1 100\n-1 -1 50\n10 20 -1\n-1 -1 -1\n",
    "-1 -1 -1\n",
    "0 0 -1\n0 0 100\n50 30 0\n50 15 0\n50 0 -1\n30 0 50\n-1 -1 -1\n",
]


@st.composite
def _row(draw):
    kind = draw(st.integers(0, 9))
    if kind == 0:
        # missing midterm or final, but never all three -1 (that's the terminator)
        m = draw(st.sampled_from([-1, draw(st.integers(0, 50))]))
        f = -1 if m != -1 else draw(st.sampled_from([-1, draw(st.integers(0, 50))]))
        r = draw(st.integers(-1, 100))
        if m == -1 and f == -1 and r == -1:
            r = draw(st.integers(0, 100))
        return m, f, r
    if kind <= 3:
        # aim at grade-boundary totals
        total = draw(st.sampled_from([0, 29, 30, 31, 49, 50, 51, 64, 65, 66, 79, 80, 81, 100]))
    elif kind <= 5:
        # D/C range, where the makeup score matters
        total = draw(st.integers(30, 49))
    else:
        total = draw(st.integers(0, 100))
    lo = max(0, total - 50)
    hi = min(50, total)
    m = draw(st.integers(lo, hi))
    f = total - m
    r = draw(st.one_of(st.sampled_from([-1, 0, 49, 50, 51, 100]), st.integers(-1, 100)))
    return m, f, r


@st.composite
def _input(draw):
    rows = draw(st.lists(_row(), min_size=0, max_size=50))
    lines = ["%d %d %d" % t for t in rows]
    lines.append("-1 -1 -1")
    return "\n".join(lines) + "\n"


def inputs():
    return _input()
