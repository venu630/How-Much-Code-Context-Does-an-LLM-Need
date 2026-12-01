# MASK_UNREACHABLE
from hypothesis import strategies as st


def _fmt(p):
    return f"{len(p)}\n{' '.join(map(str, p))}\n"


EXAMPLES = [
    "3\n2 3 1\n",
    "5\n1 2 3 4 5\n",
    "8\n8 2 7 3 4 5 6 1\n",
    "2\n1 2\n",
    "2\n2 1\n",
    _fmt(list(range(200, 0, -1))),
    _fmt(list(range(1, 201))),
    _fmt([x for pair in zip(range(1, 101), range(200, 100, -1)) for x in pair]),
    _fmt([((i * 37) % 199) + 1 for i in range(199)]),
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(2, 10), st.integers(2, 200)))
    mode = draw(st.sampled_from(["rand", "inc", "dec", "zigzag"]))
    if mode == "inc":
        p = list(range(1, n + 1))
    elif mode == "dec":
        p = list(range(n, 0, -1))
    elif mode == "zigzag":
        lo, hi = 1, n
        p = []
        t = True
        while lo <= hi:
            if t:
                p.append(hi)
                hi -= 1
            else:
                p.append(lo)
                lo += 1
            t = not t
    else:
        p = draw(st.permutations(list(range(1, n + 1))))
    return _fmt(list(p))


def inputs():
    return _gen()
