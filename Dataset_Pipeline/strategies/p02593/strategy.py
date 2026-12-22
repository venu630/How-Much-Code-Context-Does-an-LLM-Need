# MASK_UNREACHABLE
import hypothesis.strategies as st


def _fmt(pts):
    lines = [str(len(pts))] + ["%d %d" % (x, y) for x, y in pts]
    return "\n".join(lines) + "\n"


@st.composite
def _coords(draw, n):
    mode = draw(st.sampled_from(["tight", "small", "wide"]))
    if mode == "tight":
        gmax = 1
    elif mode == "small":
        gmax = 5
    else:
        gmax = 1000000 // (n + 1)
    start = draw(st.integers(1, 50))
    gaps = draw(st.lists(st.integers(1, gmax), min_size=n - 1, max_size=n - 1))
    vals = [start]
    for g in gaps:
        vals.append(vals[-1] + g)
    return vals


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 8), st.integers(2, 40), st.integers(2, 200)))
    kind = draw(st.sampled_from(["blocks", "blocks", "blocks", "random"]))
    if kind == "random":
        perm = draw(st.permutations(list(range(n))))
    else:
        cuts = sorted(draw(st.sets(st.integers(1, n - 1), max_size=min(n - 1, 20))))
        bounds = [0] + cuts + [n]
        blocks = [(bounds[i], bounds[i + 1]) for i in range(len(bounds) - 1)]
        m = len(blocks)
        order = draw(st.permutations(list(range(m))))
        dirs = draw(st.lists(st.booleans(), min_size=m, max_size=m))
        by_pos = sorted(range(m), key=lambda b: order[b])
        offs = [0] * m
        cur = 0
        for b in by_pos:
            offs[b] = cur
            cur += blocks[b][1] - blocks[b][0]
        perm = []
        for b, (s, e) in enumerate(blocks):
            L = e - s
            if dirs[b]:
                perm.extend(offs[b] + k for k in range(L))
            else:
                perm.extend(offs[b] + L - 1 - k for k in range(L))
    xs = draw(_coords(n))
    ys = draw(_coords(n))
    pts = [(xs[i], ys[perm[i]]) for i in range(n)]
    pts = draw(st.permutations(pts))
    return _fmt(pts)


def inputs():
    return _gen()


EXAMPLES = [
    "6\n1 8\n6 10\n2 7\n4 4\n9 3\n5 1\n",
    "5\n5 5\n100 100\n70 20\n81 70\n800 1\n",
    "10\n2 5\n4 4\n13 12\n12 13\n14 17\n17 19\n22 22\n16 18\n19 27\n25 26\n",
    "2\n1 1\n2 2\n",
    "2\n1 1000000\n1000000 1\n",
    "2\n1 1\n3 5\n",
    _fmt([(i, i) for i in range(1, 201)]),
    _fmt([(i * 5000, 1000001 - i * 5000) for i in range(1, 201)]),
    _fmt([(i, (i * 37) % 101 + 1) for i in range(1, 101)]),
    _fmt([(2 * i + 1, 2 * i + 2 if i % 2 == 0 else 2 * i) for i in range(0, 60)]),
]
