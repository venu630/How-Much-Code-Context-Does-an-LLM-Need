import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "4 8\n7 9 8 9\n",
    "3 8\n6 6 9\n",
    "8 5\n3 6 2 8 7 6 5 9\n",
    "33 3\n" + " ".join(["3"] * 33) + "\n",
    "1 1\n1\n",
    "1 50\n1\n",
    "50 50\n" + " ".join(["50"] * 50) + "\n",
    "50 25\n" + " ".join(["1"] * 12 + ["25"] * 26 + ["50"] * 12) + "\n",
    "24 25\n" + " ".join([str(i) for i in range(13, 25)] + [str(i) for i in range(26, 38)]) + "\n",
    "10 1\n" + " ".join(["1"] * 3 + ["2", "5", "50", "49", "7", "1", "3"]) + "\n",
]


@st.composite
def _gen(draw):
    A = draw(st.integers(1, 50))
    can_lo = A > 1
    can_hi = A < 50
    modes = ["eq_only"]
    if can_lo and can_hi:
        modes += ["mixed", "mixed", "mixed", "mixed_nozero"]
    if can_lo:
        modes += ["lo_only", "lo_eq"]
    if can_hi:
        modes += ["hi_only", "hi_eq"]
    mode = draw(st.sampled_from(modes))
    n_lo = n_eq = n_hi = 0
    if mode == "eq_only":
        n_eq = draw(st.integers(1, 50))
    elif mode == "mixed":
        n_lo = draw(st.integers(1, 12))
        n_hi = draw(st.integers(1, 12))
        n_eq = draw(st.integers(0, 50 - n_lo - n_hi))
    elif mode == "mixed_nozero":
        n_lo = draw(st.integers(1, 12))
        n_hi = draw(st.integers(1, 12))
    elif mode == "lo_only":
        n_lo = draw(st.integers(1, 50))
    elif mode == "hi_only":
        n_hi = draw(st.integers(1, 50))
    elif mode == "lo_eq":
        n_eq = draw(st.integers(1, 49))
        n_lo = draw(st.integers(1, 50 - n_eq))
    elif mode == "hi_eq":
        n_eq = draw(st.integers(1, 49))
        n_hi = draw(st.integers(1, 50 - n_eq))
    vals = []
    if n_lo:
        vals += draw(st.lists(st.integers(1, A - 1), min_size=n_lo, max_size=n_lo))
    vals += [A] * n_eq
    if n_hi:
        vals += draw(st.lists(st.integers(A + 1, 50), min_size=n_hi, max_size=n_hi))
    vals = draw(st.permutations(vals))
    return "%d %d\n%s\n" % (len(vals), A, " ".join(map(str, vals)))


def inputs():
    return _gen()
