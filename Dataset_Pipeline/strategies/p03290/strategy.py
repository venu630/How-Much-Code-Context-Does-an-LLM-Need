import itertools
from hypothesis import strategies as st


def _fmt(D, G, pc):
    lines = [f"{D} {G}"] + [f"{p} {c}" for p, c in pc]
    return "\n".join(lines) + "\n"


def _max_score(pc):
    return sum(p * 100 * (i + 1) + c for i, (p, c) in enumerate(pc))


EXAMPLES = [
    "2 700\n3 500\n5 800\n",
    "2 2000\n3 500\n5 800\n",
    "2 400\n3 500\n5 800\n",
    "5 25000\n20 1000\n40 1000\n50 1000\n30 1000\n1 1000\n",
    "1 100\n1 100\n",
    "1 200\n1 100\n",
    "1 10100000\n100 1000000\n",
    "10 100\n" + "".join("1 100\n" for _ in range(10)),
    "10 " + str(sum(100 * 100 * (i + 1) + 1000000 for i in range(10)))
    + "\n" + "".join("100 1000000\n" for _ in range(10)),
    "3 5000\n100 100\n1 1000000\n50 100\n",
]


@st.composite
def _gen(draw):
    D = draw(st.integers(1, 10))
    small_p = draw(st.booleans())
    pc = []
    for _ in range(D):
        if small_p:
            p = draw(st.integers(1, 5))
        else:
            p = draw(st.integers(1, 100))
        cmode = draw(st.integers(0, 2))
        if cmode == 0:
            c = 100 * draw(st.integers(1, 20))
        elif cmode == 1:
            c = 100 * draw(st.integers(1, 10000))
        else:
            c = draw(st.sampled_from([100, 1000000]))
        pc.append((p, c))
    mx = _max_score(pc) // 100
    full = [p * (i + 1) + c // 100 for i, (p, c) in enumerate(pc)]
    mode = draw(st.integers(0, 4))
    if mode == 0:
        g = draw(st.integers(1, mx))
    elif mode == 1:
        # around partial sums of full completions
        mask = draw(st.lists(st.booleans(), min_size=D, max_size=D))
        s = sum(f for f, m in zip(full, mask) if m)
        g = s + draw(st.integers(-1, 1))
    elif mode == 2:
        g = draw(st.sampled_from([1, mx, max(1, mx - 1)]))
    elif mode == 3:
        # just above base score without bonus for some category
        i = draw(st.integers(0, D - 1))
        g = pc[i][0] * (i + 1) + draw(st.integers(-2, 2))
    else:
        g = draw(st.integers(1, min(mx, 50)))
    g = max(1, min(mx, g))
    return _fmt(D, g * 100, pc)


def inputs():
    return _gen()
