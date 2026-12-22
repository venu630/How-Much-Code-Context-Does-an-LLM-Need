from hypothesis import strategies as st

EXAMPLES = [
    "4\n2 3 5\n2 1 5\n1 2 5\n3 2 5\n",
    "2\n0 0 100\n1 1 98\n",
    "3\n99 1 191\n100 1 192\n99 0 192\n",
    "3\n0 0 1\n1 0 0\n0 1 0\n",
    "3\n100 100 1000000000\n99 100 999999999\n100 99 999999999\n",
    "7\n5 5 2\n4 5 1\n6 5 1\n5 4 1\n5 6 1\n0 0 0\n100 100 0\n",
    "6\n0 100 0\n50 50 1\n49 50 0\n51 50 0\n50 49 0\n50 51 0\n",
    "5\n100 0 0\n0 0 3\n1 0 2\n0 1 2\n20 20 0\n",
]


def _alt(cx, cy, H, x, y):
    return max(H - abs(x - cx) - abs(y - cy), 0)


def _count_solutions(pts):
    pos = [p for p in pts if p[2] > 0]
    if not pos:
        return 2
    mx = max(pos, key=lambda p: p[2])
    cnt = 0
    for i in range(101):
        for j in range(101):
            Hc = mx[2] + abs(mx[0] - i) + abs(mx[1] - j)
            if Hc < 1:
                continue
            ok = True
            for x, y, h in pts:
                if max(Hc - abs(x - i) - abs(y - j), 0) != h:
                    ok = False
                    break
            if ok:
                cnt += 1
                if cnt >= 2:
                    return cnt
    return cnt


@st.composite
def _gen(draw):
    cx = draw(st.integers(0, 100))
    cy = draw(st.integers(0, 100))
    if draw(st.booleans()):
        cx = draw(st.sampled_from([0, 100, cx]))
        cy = draw(st.sampled_from([0, 100, cy]))
    H = draw(st.one_of(
        st.integers(1, 5),
        st.integers(1, 250),
        st.integers(1, 10**9),
        st.just(10**9),
    ))
    mode = draw(st.sampled_from(["near", "any", "mixed"]))
    if mode == "near":
        r = draw(st.integers(1, 10))
        coord = st.tuples(
            st.integers(max(0, cx - r), min(100, cx + r)),
            st.integers(max(0, cy - r), min(100, cy + r)),
        )
    elif mode == "any":
        coord = st.tuples(st.integers(0, 100), st.integers(0, 100))
    else:
        r = draw(st.integers(1, 5))
        coord = st.one_of(
            st.tuples(st.integers(0, 100), st.integers(0, 100)),
            st.tuples(
                st.integers(max(0, cx - r), min(100, cx + r)),
                st.integers(max(0, cy - r), min(100, cy + r)),
            ),
        )
    maxn = draw(st.sampled_from([3, 10, 30, 95]))
    coords = draw(st.lists(coord, min_size=1, max_size=maxn, unique=True))
    pts = [(x, y, _alt(cx, cy, H, x, y)) for x, y in coords]
    if _count_solutions(pts) != 1:
        present = set(coords)
        for dx, dy in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]:
            x, y = cx + dx, cy + dy
            if 0 <= x <= 100 and 0 <= y <= 100 and (x, y) not in present:
                present.add((x, y))
                pts.append((x, y, _alt(cx, cy, H, x, y)))
    order = draw(st.permutations(list(range(len(pts)))))
    pts = [pts[k] for k in order]
    lines = [str(len(pts))] + ["%d %d %d" % p for p in pts]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
