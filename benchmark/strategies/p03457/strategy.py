# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(pts):
    lines = [str(len(pts))]
    for t, x, y in pts:
        lines.append(f"{t} {x} {y}")
    return "\n".join(lines) + "\n"


EXAMPLES = [
    "2\n3 1 2\n6 1 1\n",
    "1\n2 100 100\n",
    "2\n5 1 1\n100 1 1\n",
    "1\n1 0 1\n",
    "1\n1 0 0\n",
    "1\n100000 100000 0\n",
    "1\n100000 50000 50000\n",
    "3\n1 1 0\n2 1 1\n3 0 1\n",
    "1\n100000 100000 100000\n",
    _fmt([(i, (i + 1) // 2, i // 2) for i in range(1, 201)]),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    small = draw(st.booleans())
    hi = max(n, 400) if small else 100000
    ts = sorted(draw(st.sets(st.integers(min_value=1, max_value=hi), min_size=n, max_size=n)))
    pts = []
    pt, px, py = 0, 0, 0
    for t in ts:
        mode = draw(st.integers(min_value=0, max_value=3))
        if mode <= 1:
            # attempt a reachable point from previous
            dt = t - pt
            k = draw(st.integers(min_value=0, max_value=min(dt, 300)))
            if (dt - k) % 2 == 1:
                k = max(0, k - 1) if k > 0 else (1 if dt >= 1 else 0)
            dx = draw(st.integers(min_value=-k, max_value=k))
            rem = k - abs(dx)
            dy = rem if draw(st.booleans()) else -rem
            x = min(100000, max(0, px + dx))
            y = min(100000, max(0, py + dy))
        elif mode == 2:
            # x+y == t style (matches reference's check sometimes)
            s = min(t, 200000)
            x = draw(st.integers(min_value=max(0, s - 100000), max_value=min(100000, s)))
            y = s - x
        else:
            x = draw(st.integers(min_value=0, max_value=100000))
            y = draw(st.integers(min_value=0, max_value=100000))
        pts.append((t, x, y))
        pt, px, py = t, x, y
    return _fmt(pts)


def inputs():
    return _gen()
