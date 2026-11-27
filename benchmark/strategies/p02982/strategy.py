# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "3 2\n1 2\n5 5\n-2 8\n",
    "3 4\n-3 7 8 2\n-12 1 10 2\n-2 8 9 3\n",
    "5 1\n1\n2\n3\n4\n5\n",
    "2 1\n-20\n20\n",
    "2 10\n" + " ".join(["-20"] * 10) + "\n" + " ".join(["20"] * 10) + "\n",
    "10 10\n" + "".join(" ".join(str((i * 7 + j * 3) % 41 - 20) for j in range(10)) + "\n" for i in range(10)),
    "4 2\n0 0\n3 4\n0 4\n3 0\n",
    "10 1\n" + "".join(f"{v}\n" for v in range(-20, 20, 4)),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 10))
    d = draw(st.integers(1, 10))
    mode = draw(st.sampled_from(["full", "small", "axis"]))
    if mode == "full":
        coord = st.integers(-20, 20)
    else:
        coord = st.integers(-3, 3)
    pts = []
    seen = set()
    attempts = 0
    while len(pts) < n:
        attempts += 1
        if mode == "axis":
            k = draw(st.integers(0, d - 1))
            p = [0] * d
            p[k] = draw(st.integers(-20, 20))
            if attempts > 50:
                p = [draw(st.integers(-20, 20)) for _ in range(d)]
        else:
            p = [draw(coord) for _ in range(d)]
            if attempts > 50:
                p = [draw(st.integers(-20, 20)) for _ in range(d)]
        t = tuple(p)
        if t in seen:
            continue
        seen.add(t)
        pts.append(p)
    lines = [f"{n} {d}"] + [" ".join(map(str, p)) for p in pts]
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
