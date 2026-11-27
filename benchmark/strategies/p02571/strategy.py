# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "cabacc\nabc\n",
    "codeforces\natcoder\n",
    "a\na\n",
    "a\nb\n",
    "aaaaa\naaaaa\n",
    "abcde\nfghij\n",
    "z" * 200 + "\n" + "a" * 200 + "\n",
    "ab" * 100 + "\n" + "ba" * 50 + "\n",
    "abcabcabcabc\nbca\n",
]


@st.composite
def _gen(draw):
    alpha_size = draw(st.sampled_from([1, 2, 3, 26]))
    alphabet = string.ascii_lowercase[:alpha_size]
    n = draw(st.integers(min_value=1, max_value=200))
    s = draw(st.text(alphabet=alphabet, min_size=n, max_size=n))
    m = draw(st.integers(min_value=1, max_value=n))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        t = draw(st.text(alphabet=alphabet, min_size=m, max_size=m))
    else:
        start = draw(st.integers(min_value=0, max_value=n - m))
        t = list(s[start:start + m])
        k = draw(st.integers(min_value=0, max_value=min(m, 5)))
        for _ in range(k):
            pos = draw(st.integers(min_value=0, max_value=m - 1))
            t[pos] = draw(st.sampled_from(string.ascii_lowercase))
        t = "".join(t)
    return s + "\n" + t + "\n"


def inputs():
    return _gen()
