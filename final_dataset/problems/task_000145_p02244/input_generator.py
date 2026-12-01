import math
import string
import itertools
from hypothesis import strategies as st

_CACHE = {}


def _solutions():
    if "sols" in _CACHE:
        return _CACHE["sols"]
    sols = []
    for perm in itertools.permutations(range(8)):
        if len(set(r + perm[r] for r in range(8))) == 8 and len(set(r - perm[r] for r in range(8))) == 8:
            sols.append(tuple(perm))
    _CACHE["sols"] = sols
    return sols


def _fmt(queens):
    lines = [str(len(queens))]
    for r, c in queens:
        lines.append("%d %d" % (r, c))
    return "\n".join(lines) + "\n"


@st.composite
def _gen(draw):
    sols = _solutions()
    idx = draw(st.integers(min_value=0, max_value=len(sols) - 1))
    sol = sols[idx]
    order = draw(st.permutations(list(range(8))))
    chosen = []
    for r in order:
        chosen.append((r, sol[r]))
        cnt = 0
        for s in sols:
            if all(s[rr] == cc for rr, cc in chosen):
                cnt += 1
        if cnt == 1:
            break
    remaining = [(r, sol[r]) for r in order if (r, sol[r]) not in chosen]
    extra = draw(st.integers(min_value=0, max_value=len(remaining)))
    chosen = chosen + remaining[:extra]
    chosen = draw(st.permutations(chosen))
    return _fmt(list(chosen))


def inputs():
    return _gen()


EXAMPLES = [
    "2\n2 2\n5 3\n",
    "8\n0 0\n1 4\n2 7\n3 5\n4 2\n5 6\n6 1\n7 3\n",
    "7\n0 0\n1 4\n2 7\n3 5\n4 2\n5 6\n6 1\n",
    "7\n1 4\n2 7\n3 5\n4 2\n5 6\n6 1\n7 3\n",
    "8\n7 4\n6 1\n5 3\n4 6\n3 2\n2 7\n1 5\n0 0\n",
    "7\n0 7\n1 3\n2 0\n3 2\n5 1\n6 6\n7 4\n",
    "8\n0 6\n1 0\n2 2\n3 7\n4 5\n5 3\n6 1\n7 4\n",
    "7\n0 6\n1 0\n2 2\n3 7\n4 5\n6 1\n7 4\n",
]
