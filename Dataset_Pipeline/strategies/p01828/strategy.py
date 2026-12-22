# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "acmicpc\ntsukuba\n",
    "hoge\nmoen\n",
    "abcdefg\nxacxegx\n",
    "a\nb\n",
    "ab\nba\n",
    "ab\ncd\n",
    "a" * 200 + "\n" + "a" * 200 + "\n",
    "ab" * 100 + "\n" + "c" * 200 + "\n",
    "abcabcabc\nzzzzzzzzz\n",
]

_letters = st.sampled_from(string.ascii_lowercase)


@st.composite
def _random_pair(draw):
    n = draw(st.integers(1, 200))
    alpha = draw(st.sampled_from(["ab", "abc", string.ascii_lowercase]))
    ch = st.sampled_from(alpha)
    s = "".join(draw(st.lists(ch, min_size=n, max_size=n)))
    t = "".join(draw(st.lists(ch, min_size=n, max_size=n)))
    return s + "\n" + t + "\n"


@st.composite
def _planted(draw):
    n = draw(st.integers(1, 200))
    s = "".join(draw(st.lists(_letters, min_size=n, max_size=n)))
    off = draw(st.integers(0, 1))
    need = [s[i * 2 + off] for i in range(n // 2)]
    # place need as subsequence in t of length n
    extra = n - len(need)
    positions = sorted(draw(st.lists(st.integers(0, n - 1), min_size=len(need),
                                     max_size=len(need), unique=True)))
    t = [None] * n
    for p, c in zip(positions, need):
        t[p] = c
    for i in range(n):
        if t[i] is None:
            t[i] = draw(_letters)
    _ = extra
    return s + "\n" + "".join(t) + "\n"


def inputs():
    return st.one_of(_random_pair(), _planted())
