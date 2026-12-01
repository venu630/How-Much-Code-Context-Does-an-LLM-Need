import hypothesis.strategies as st

EXAMPLES = [
    "3 4 2\n2 2\n1 4\n",
    "5 2 2\n2 1\n4 2\n",
    "5 5 4\n3 1\n3 5\n1 3\n5 3\n",
    "100000 100000 1\n50000 50000\n",
    "2 2 1\n1 2\n",
    "2 2 2\n1 2\n2 1\n",
    "4 4 5\n2 2\n3 3\n2 3\n3 2\n4 3\n",
    "6 6 6\n1 2\n2 3\n3 4\n4 5\n5 6\n2 2\n",
    "100000 100000 4\n2 2\n3 3\n99999 99999\n50000 2\n",
    "2 100000 3\n1 50000\n2 3\n1 99999\n",
]


@st.composite
def _gen(draw):
    H = draw(st.one_of(st.integers(2, 6), st.integers(2, 40), st.integers(2, 100000)))
    W = draw(st.one_of(st.integers(2, 6), st.integers(2, 40), st.integers(2, 100000)))
    total = H * W - 2
    if total <= 5000:
        maxN = min(200, total)
        N = draw(st.integers(1, maxN))
        idxs = draw(st.lists(st.integers(1, H * W - 2), min_size=N, max_size=N, unique=True))
        cells = [(i // W + 1, i % W + 1) for i in idxs]
    else:
        maxN = draw(st.integers(1, 200))
        mode = draw(st.sampled_from(["cluster", "uniform", "diag"]))
        if mode == "uniform":
            rr = (1, H)
            cc = (1, W)
        else:
            span_r = draw(st.integers(0, min(H - 1, 60)))
            span_c = draw(st.integers(0, min(W - 1, 60)))
            r0 = draw(st.integers(1, H - span_r))
            c0 = draw(st.integers(1, W - span_c))
            rr = (r0, r0 + span_r)
            cc = (c0, c0 + span_c)
        if mode == "diag":
            # staircase-ish: points with r - c roughly constant
            k = draw(st.integers(1, maxN))
            base = draw(st.lists(st.integers(0, 60), min_size=1, max_size=k))
            cells = []
            for t in base:
                r = min(H, rr[0] + t)
                c = min(W, cc[0] + t + draw(st.integers(-1, 1)) if cc[0] + t > 1 else cc[0] + t)
                c = max(1, min(W, c))
                cells.append((r, c))
            cells = list(dict.fromkeys(cells))
        else:
            cells = draw(st.lists(
                st.tuples(st.integers(rr[0], rr[1]), st.integers(cc[0], cc[1])),
                min_size=1, max_size=maxN, unique=True))
    cells = [p for p in cells if p != (1, 1) and p != (H, W)]
    if not cells:
        cells = [(1, 2)]
    cells = cells[:200]
    lines = ["%d %d %d" % (H, W, len(cells))]
    lines += ["%d %d" % p for p in cells]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
