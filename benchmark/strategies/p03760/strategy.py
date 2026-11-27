# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "xyz\nabc\n",
    "atcoderbeginnercontest\natcoderregularcontest\n",
    "a\nb\n",
    "ab\nc\n",
    "z\nz\n",
    "a" * 50 + "\n" + "b" * 50 + "\n",
    "q" * 50 + "\n" + "w" * 49 + "\n",
    "abcdefghijklmnopqrstuvwxyz\nzyxwvutsrqponmlkjihgfedcba\n",
]

@st.composite
def _gen(draw):
    le = draw(st.integers(min_value=1, max_value=50))
    d = draw(st.integers(min_value=0, max_value=1))
    lo = le + d
    if lo > 50:
        lo = 50
        le = 50 if d == 0 else 49
    alpha = draw(st.sampled_from([string.ascii_lowercase, "ab", "z"]))
    o = draw(st.text(alphabet=alpha, min_size=lo, max_size=lo))
    e = draw(st.text(alphabet=alpha, min_size=le, max_size=le))
    return o + "\n" + e + "\n"

def inputs():
    return _gen()
