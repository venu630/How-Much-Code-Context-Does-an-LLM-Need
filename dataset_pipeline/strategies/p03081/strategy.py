import math, string, itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3 4\nABC\nA L\nB L\nB R\nA R\n",
    "8 3\nAABCBDBA\nA L\nB R\nA R\n",
    "10 15\nSNCZWRCEWB\nB R\nR R\nE R\nW R\nZ L\nS R\nQ L\nW L\nB R\nC L\nA L\nN L\nE R\nZ L\nS L\n",
    "1 1\nA\nA R\n",
    "1 1\nA\nA L\n",
    "3 2\nABC\nB R\nC R\n",
    "200 200\n" + "A" * 200 + "\n" + "A R\n" * 200,
    "5 1\nABCDE\nZ L\n",
    "6 6\nABABAB\nA R\nB R\nA R\nB R\nA R\nB R\n",
    "4 3\nAAAA\nA R\nA L\nA R\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if draw(st.booleans()):
        n = draw(st.integers(1, 8))
    else:
        n = draw(st.integers(1, 200))
    if draw(st.booleans()):
        q = draw(st.integers(1, 10))
    else:
        q = draw(st.integers(1, 200))
    if mode == 3:
        alpha = string.ascii_uppercase
    else:
        k = draw(st.integers(1, 4))
        alpha = string.ascii_uppercase[:k]
    s = "".join(draw(st.lists(st.sampled_from(alpha), min_size=n, max_size=n)))
    if mode in (0, 1):
        dirs = st.sampled_from(["R", "R", "R", "R", "L"])
    else:
        dirs = st.sampled_from(["R", "L"])
    if mode == 1:
        tchars = st.sampled_from(sorted(set(s)))
    elif mode == 3:
        tchars = st.sampled_from(string.ascii_uppercase)
    else:
        tchars = st.sampled_from(alpha)
    lines = []
    for _ in range(q):
        t = draw(tchars)
        d = draw(dirs)
        lines.append(f"{t} {d}")
    return f"{n} {q}\n{s}\n" + "\n".join(lines) + "\n"


def inputs():
    return _gen()
