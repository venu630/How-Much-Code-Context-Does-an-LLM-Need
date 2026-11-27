# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "2 2 3\n1 1 3\n2 1 4\n1 2 5\n",
    "2 5 5\n1 1 3\n2 4 20\n1 2 1\n1 3 4\n1 4 2\n",
    "4 5 10\n2 5 12\n1 5 12\n2 3 15\n1 2 20\n1 1 28\n2 4 26\n3 2 27\n4 5 21\n3 5 10\n1 3 10\n",
    "1 1 1\n1 1 1000000000\n",
    "1 6 6\n1 1 5\n1 2 1\n1 3 7\n1 4 2\n1 5 9\n1 6 3\n",
    "3000 1 3\n1 1 1000000000\n1500 1 1000000000\n3000 1 1\n",
    "1 3000 5\n1 1 1000000000\n1 2 1000000000\n1 3 1000000000\n1 4 1000000000\n1 3000 1000000000\n",
    "3 3 9\n1 1 1\n1 2 1\n1 3 1\n2 1 1\n2 2 1\n2 3 1\n3 1 1\n3 2 1\n3 3 1\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.sampled_from(["small", "medium", "thin", "dense_rows"]))
    if mode == "small":
        R = draw(st.integers(1, 5))
        C = draw(st.integers(1, 5))
    elif mode == "medium":
        R = draw(st.integers(1, 40))
        C = draw(st.integers(1, 40))
    elif mode == "thin":
        if draw(st.booleans()):
            R = 1
            C = draw(st.integers(1, 200))
        else:
            R = draw(st.integers(1, 200))
            C = 1
    else:
        R = draw(st.integers(1, 4))
        C = draw(st.integers(4, 30))
    total = R * C
    K = draw(st.integers(1, min(200, total)))
    perm = draw(st.permutations(list(range(total))))
    cells = perm[:K]
    vmode = draw(st.sampled_from(["any", "small", "big"]))
    if vmode == "any":
        vs = st.integers(1, 10**9)
    elif vmode == "small":
        vs = st.integers(1, 10)
    else:
        vs = st.sampled_from([1, 10**9, 10**9 - 1, 5 * 10**8])
    lines = ["%d %d %d" % (R, C, K)]
    for idx in cells:
        r = idx // C + 1
        c = idx % C + 1
        v = draw(vs)
        lines.append("%d %d %d" % (r, c, v))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
