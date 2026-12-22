# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "redcoder\n",
    "vvvvvv\n",
    "abcdabc\n",
    "a\n",
    "ab\n",
    "aa\n",
    "z" * 100 + "\n",
    ("ab" * 50) + "\n",
    string.ascii_lowercase * 3 + "abcdefghijklmnopqrstuv\n",
    "abcba\n",
]


@st.composite
def _pal_based(draw):
    n = draw(st.integers(min_value=1, max_value=100))
    alpha = draw(st.sampled_from(["ab", "abc", string.ascii_lowercase]))
    half = draw(st.lists(st.sampled_from(alpha), min_size=(n + 1) // 2, max_size=(n + 1) // 2))
    s = half + half[: n // 2][::-1]
    k = draw(st.integers(min_value=0, max_value=min(5, n)))
    for _ in range(k):
        idx = draw(st.integers(min_value=0, max_value=n - 1))
        s[idx] = draw(st.sampled_from(string.ascii_lowercase))
    return "".join(s) + "\n"


@st.composite
def _random_str(draw):
    alpha = draw(st.sampled_from(["a", "ab", "abc", string.ascii_lowercase]))
    s = draw(st.text(alphabet=alpha, min_size=1, max_size=100))
    return s + "\n"


def inputs():
    return st.one_of(_pal_based(), _random_str())
