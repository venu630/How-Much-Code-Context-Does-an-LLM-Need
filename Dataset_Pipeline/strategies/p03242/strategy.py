# MASK_UNREACHABLE
from hypothesis import strategies as st
import itertools

EXAMPLES = ["".join(p) + "\n" for p in itertools.product("19", repeat=3)]


def inputs():
    return st.lists(st.sampled_from(["1", "9"]), min_size=3, max_size=3).map(lambda l: "".join(l) + "\n")
