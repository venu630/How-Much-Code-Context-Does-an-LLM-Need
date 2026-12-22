from hypothesis import strategies as st

MAXC = 10 ** 9


def _fmt(red, blue):
    n = len(red)
    lines = [str(n)]
    for x, y, c in red:
        lines.append(f"{x} {y} {c}")
    for x, y, c in blue:
        lines.append(f"{x} {y} {c}")
    return "\n".join(lines) + "\n"


@st.composite
def _inputs(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 20), st.integers(1, 60)))
    mode = draw(st.sampled_from(["small", "full", "bound", "mixed"]))
    if mode == "small":
        hi = draw(st.integers(0, 10))
        coord = st.integers(0, hi)
    elif mode == "full":
        coord = st.integers(0, MAXC)
    elif mode == "bound":
        coord = st.sampled_from([0, MAXC])
    else:
        coord = st.one_of(st.integers(0, 10), st.integers(0, MAXC),
                          st.sampled_from([0, MAXC, MAXC - 1, 1]))
    cnt = st.one_of(st.integers(1, 10), st.sampled_from([1, 10]))
    rc = [draw(cnt) for _ in range(n)]
    bc = [draw(cnt) for _ in range(n)]
    S = sum(rc)
    i = 0
    while sum(bc) > S:
        if bc[i % n] > 1:
            bc[i % n] -= 1
        i += 1
    i = 0
    while sum(bc) < S:
        if bc[i % n] < 10:
            bc[i % n] += 1
        i += 1
    red = [(draw(coord), draw(coord), rc[k]) for k in range(n)]
    blue = [(draw(coord), draw(coord), bc[k]) for k in range(n)]
    return _fmt(red, blue)


def inputs():
    return _inputs()


EXAMPLES = [
    "2\n0 0 1\n3 2 1\n2 2 1\n5 0 1\n",
    "3\n0 0 1\n2 2 1\n0 0 2\n1 1 1\n1 1 1\n3 3 2\n",
    "10\n582463373 690528069 8\n621230322 318051944 4\n356524296 974059503 6\n372751381 111542460 9\n392867214 581476334 6\n606955458 513028121 5\n882201596 791660614 9\n250465517 91918758 3\n618624774 406956634 6\n426294747 736401096 5\n974896051 888765942 5\n726682138 336960821 3\n715144179 82444709 6\n599055841 501257806 6\n390484433 962747856 4\n912334580 219343832 8\n570458984 648862300 6\n638017635 572157978 10\n435958984 585073520 7\n445612658 234265014 6\n",
    "1\n0 0 1\n0 0 1\n",
    "1\n0 0 10\n1000000000 1000000000 10\n",
    "3\n5 5 3\n5 5 7\n5 5 2\n5 5 4\n5 5 4\n5 5 4\n",
    "4\n0 0 10\n1000000000 0 1\n0 1000000000 5\n1000000000 1000000000 4\n1000000000 1000000000 5\n0 1000000000 5\n1000000000 0 5\n0 0 5\n",
    _fmt([(i * 19999999 % (MAXC + 1), i * 7777777 % (MAXC + 1), 10) for i in range(50)],
         [(i * 12345678 % (MAXC + 1), i * 98765431 % (MAXC + 1), 10) for i in range(50)]),
]
