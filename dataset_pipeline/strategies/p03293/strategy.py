# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "kyoto\ntokyo\n",
    "abc\narc\n",
    "aaaaaaaaaaaaaaab\naaaaaaaaaaaaaaab\n",
    "ab\nba\n",
    "ab\nab\n",
    "ab\naa\n",
    "z" * 100 + "\n" + "z" * 100 + "\n",
    ("abcdefghij" * 10) + "\n" + ("ghijabcdef" * 10) + "\n",
    ("a" * 99 + "b") + "\n" + ("a" * 98 + "ba") + "\n",
    "abab\nbaba\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=100))
    alpha = draw(st.sampled_from(["ab", "abc", string.ascii_lowercase, "a"]))
    s = "".join(draw(st.lists(st.sampled_from(alpha), min_size=n, max_size=n)))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        k = draw(st.integers(0, n - 1))
        t = s[k:] + s[:k]
    elif mode == 1:
        t = "".join(draw(st.lists(st.sampled_from(alpha), min_size=n, max_size=n)))
    elif mode == 2:
        k = draw(st.integers(0, n - 1))
        t = s[k:] + s[:k]
        i = draw(st.integers(0, n - 1))
        c = draw(st.sampled_from(string.ascii_lowercase))
        t = t[:i] + c + t[i + 1:]
    else:
        t = "".join(draw(st.permutations(list(s))))
    return s + "\n" + t + "\n"


def inputs():
    return _gen()
