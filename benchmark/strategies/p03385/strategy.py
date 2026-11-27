# MASK_UNREACHABLE
from hypothesis import strategies as st
import itertools

EXAMPLES = ["bac\n", "bab\n", "abc\n", "aaa\n", "ccc\n", "cba\n", "aab\n", "bbc\n"]

_perms = ["".join(p) for p in itertools.permutations("abc")]

def inputs():
    rand = st.lists(st.sampled_from("abc"), min_size=3, max_size=3).map(lambda l: "".join(l) + "\n")
    perm = st.sampled_from(_perms).map(lambda s: s + "\n")
    return st.one_of(rand, perm)
