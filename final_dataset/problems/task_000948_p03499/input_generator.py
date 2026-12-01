import math
import string
import itertools
from hypothesis import strategies as st


def _fmt(ps):
    return f"{len(ps)}\n{' '.join(map(str, ps))}\n"


EXAMPLES = [
    "2\n0 0\n",
    "5\n0 1 1 0 4\n",
    "31\n0 1 0 2 4 0 4 1 6 4 3 9 7 3 7 2 15 6 12 10 12 16 5 3 20 1 25 20 23 24 23\n",
    "1\n0\n",
    _fmt([0] * 200),                                   # star
    _fmt([i for i in range(200)]),                      # chain (no branching)
    _fmt([(i - 1) // 2 + 0 for i in range(1, 201)]),    # binary-ish tree: p_i = (i-1)//2
    _fmt([max(0, i - 2) if i % 2 == 0 else i - 1 for i in range(1, 151)]),  # caterpillar
    _fmt([0, 0] + [i - 2 for i in range(3, 101)]),      # two long branches from root
    "4\n0 1 1 1\n",
]


@st.composite
def _tree(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.sampled_from(["random", "random", "chainish", "star", "deep"]))
    ps = []
    for i in range(1, n + 1):
        if mode == "random":
            p = draw(st.integers(min_value=0, max_value=i - 1))
        elif mode == "chainish":
            if draw(st.integers(min_value=0, max_value=3)) == 0:
                p = draw(st.integers(min_value=0, max_value=i - 1))
            else:
                p = i - 1
        elif mode == "star":
            p = draw(st.integers(min_value=0, max_value=min(i - 1, 3)))
        else:  # deep: parent among recent few
            lo = max(0, i - 4)
            p = draw(st.integers(min_value=lo, max_value=i - 1))
        ps.append(p)
    return _fmt(ps)


def inputs():
    return _tree()
