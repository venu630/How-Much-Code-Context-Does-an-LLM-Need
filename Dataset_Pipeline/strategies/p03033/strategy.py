import hypothesis.strategies as st


def _fmt(works, ds):
    lines = ["%d %d" % (len(works), len(ds))]
    for s, t, x in works:
        lines.append("%d %d %d" % (s, t, x))
    for d in ds:
        lines.append(str(d))
    return "\n".join(lines) + "\n"


def _filter(works):
    # Keep only roadworks whose interval does not overlap an already kept
    # roadwork at the same X (the statement requires this).
    kept = []
    by_x = {}
    for s, t, x in works:
        ok = True
        for (a, b) in by_x.get(x, []):
            if s < b and a < t:
                ok = False
                break
        if ok:
            kept.append((s, t, x))
            by_x.setdefault(x, []).append((s, t))
    return kept


EXAMPLES = [
    "4 6\n1 3 2\n7 13 10\n18 20 13\n3 4 2\n0\n1\n2\n3\n5\n8\n",
    "1 1\n0 1 1\n0\n",
    "1 1\n0 1000000000 1000000000\n1000000000\n",
    "5 5\n0 100 5\n0 100 3\n0 100 8\n0 100 1\n0 100 10\n0\n1\n2\n50\n99\n",
    "6 6\n0 2 3\n2 4 3\n4 6 3\n1 10 7\n3 8 2\n0 20 9\n0\n1\n2\n3\n4\n5\n",
    "3 4\n10 20 5\n10 20 4\n10 20 6\n0\n5\n10\n20\n",
    "4 3\n0 1000000000 1\n0 1000000000 2\n0 1000000000 1000000000\n500 600 3\n0\n999999998\n1000000000\n",
    "7 8\n5 30 4\n6 25 2\n7 20 9\n8 40 1\n2 9 3\n9 12 6\n0 3 5\n0\n2\n3\n4\n6\n10\n15\n35\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.sampled_from(["small", "small", "medium", "large"]))
    if mode == "small":
        tmax, xmax, dmax = 30, 15, 30
    elif mode == "medium":
        tmax, xmax, dmax = 1000, 300, 1000
    else:
        tmax, xmax, dmax = 10**9, 10**9, 10**9

    n = draw(st.integers(1, 80))
    raw = []
    for _ in range(n):
        s = draw(st.integers(0, tmax - 1))
        length = draw(st.integers(1, max(1, min(tmax - s, tmax // 2 + 1))))
        t = min(tmax, s + length)
        x = draw(st.integers(1, xmax))
        raw.append((s, t, x))
    works = _filter(raw)

    q = draw(st.integers(1, 80))
    ds = draw(st.sets(st.integers(0, dmax), min_size=1, max_size=q))
    ds = sorted(ds)
    return _fmt(works, ds)


def inputs():
    return _gen()
