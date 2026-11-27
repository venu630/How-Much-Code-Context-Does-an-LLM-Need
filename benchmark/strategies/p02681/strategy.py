# MASK_UNREACHABLE
# The reference program does `from fractions import gcd` at import time, which raises
# ImportError on modern Python (3.9+). The program crashes before reading any input,
# so the main block (the region of interest) cannot run for any input. No change to
# the generator can avoid this.
import hypothesis.strategies as st
import string

EXAMPLES = [
    "chokudai\nchokudaiz\n",
    "snuke\nsnekee\n",
    "a\naa\n",
    "a\nba\n",
    "abcdefghij\nabcdefghijk\n",
    "zzzzzzzzzz\nzzzzzzzzzzz\n",
    "zzzzzzzzzz\nzzzzzzzzzaz\n",
    "abc\nabdd\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 10))
    alpha = draw(st.sampled_from([string.ascii_lowercase, "ab", "a", "xyz"]))
    s = "".join(draw(st.lists(st.sampled_from(alpha), min_size=n, max_size=n)))
    mode = draw(st.integers(0, 3))
    c = draw(st.sampled_from(alpha))
    if mode <= 1:
        # Yes case: T is S with one character appended.
        t = s + c
    elif mode == 2:
        # No case: change one character of the prefix, then append.
        i = draw(st.integers(0, n - 1))
        repl = draw(st.sampled_from([x for x in string.ascii_lowercase if x != s[i]]))
        t = s[:i] + repl + s[i + 1:] + c
    else:
        # Arbitrary T of length n + 1.
        t = "".join(draw(st.lists(st.sampled_from(alpha), min_size=n + 1, max_size=n + 1)))
    return s + "\n" + t + "\n"


def inputs():
    return _gen()
