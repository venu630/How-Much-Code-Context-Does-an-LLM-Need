# MASK_UNREACHABLE
from hypothesis import strategies as st

LIM = 10000


def _fmt(cx, cy, r, lines):
    out = [f"{cx} {cy} {r}", str(len(lines))]
    for (a, b, c, d) in lines:
        out.append(f"{a} {b} {c} {d}")
    return "\n".join(out) + "\n"


EXAMPLES = [
    "2 1 1\n2\n0 1 4 1\n3 0 3 3\n",
    "0 0 1\n1\n0 0 1 0\n",
    "0 0 10000\n4\n-10000 -10000 10000 10000\n0 10000 1 10000\n-10000 0 -10000 5\n0 0 0 1\n",
    "10000 10000 10000\n3\n10000 10000 -10000 -10000\n0 10000 0 -10000\n10000 0 -10000 0\n",
    "-10000 -10000 1\n2\n-10000 -10000 10000 10000\n-10000 -9999 -9999 -9999\n",
    "5 5 3\n5\n5 5 6 5\n5 5 5 6\n5 8 9 8\n2 0 2 10\n4 4 7 9\n",
    "0 0 5\n3\n3 4 -3 -4\n0 0 3 4\n-5 3 -5 -3\n",
    "-3 7 100\n2\n-3 7 10000 -10000\n-103 -10000 -103 10000\n",
]


@st.composite
def _case(draw):
    cx = draw(st.integers(-LIM, LIM))
    cy = draw(st.integers(-LIM, LIM))
    r = draw(st.one_of(st.integers(1, 10), st.integers(1, LIM)))
    q = draw(st.integers(1, 30))
    lines = []
    for _ in range(q):
        kind = draw(st.integers(0, 9))
        if kind == 0:
            # axis-aligned tangent
            opts = []
            if -LIM <= cy + r <= LIM:
                opts.append(("h", cy + r))
            if -LIM <= cy - r <= LIM:
                opts.append(("h", cy - r))
            if -LIM <= cx + r <= LIM:
                opts.append(("v", cx + r))
            if -LIM <= cx - r <= LIM:
                opts.append(("v", cx - r))
            if opts:
                t, v = draw(st.sampled_from(opts))
                a = draw(st.integers(-LIM, LIM))
                b = draw(st.integers(-LIM, LIM).filter(lambda z: z != a))
                if t == "h":
                    lines.append((a, v, b, v))
                else:
                    lines.append((v, a, v, b))
                continue
        # point strictly inside circle
        if r == 1:
            px, py = cx, cy
        else:
            m = r - 1
            dx = draw(st.integers(-m, m))
            lim2 = r * r - 1 - dx * dx
            mdy = int(lim2 ** 0.5) if lim2 > 0 else 0
            while mdy * mdy > lim2:
                mdy -= 1
            while (mdy + 1) * (mdy + 1) <= lim2:
                mdy += 1
            dy = draw(st.integers(-mdy, mdy))
            px, py = cx + dx, cy + dy
            if not (-LIM <= px <= LIM and -LIM <= py <= LIM):
                px, py = cx, cy
        mode = draw(st.integers(0, 2))
        if mode == 0:
            qx = draw(st.integers(-LIM, LIM))
            qy = draw(st.integers(-LIM, LIM))
        else:
            qx = max(-LIM, min(LIM, px + draw(st.integers(-5, 5))))
            qy = max(-LIM, min(LIM, py + draw(st.integers(-5, 5))))
        if (qx, qy) == (px, py):
            qx = px + 1 if px < LIM else px - 1
        if draw(st.booleans()):
            lines.append((px, py, qx, qy))
        else:
            lines.append((qx, qy, px, py))
    return _fmt(cx, cy, r, lines)


def inputs():
    return _case()
