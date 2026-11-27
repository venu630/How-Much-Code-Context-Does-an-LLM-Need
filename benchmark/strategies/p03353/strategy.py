# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "aba\n4\n",
    "atcoderandatcodeer\n5\n",
    "z\n1\n",
    "a\n1\n",
    "aa\n2\n",
    "aaaaa\n5\n",
    "ab\n3\n",
    "abcabcabcabc\n5\n",
    "z" * 200 + "\n5\n",
    ("qwertyuiopasdfghjklzxcvbnm" * 7)[:180] + "\n3\n",
]


def _limit(s):
    seen = set()
    n = len(s)
    for i in range(n):
        for j in range(i + 1, min(n, i + 5) + 1):
            seen.add(s[i:j])
    return min(5, len(seen))


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        alpha = draw(st.sampled_from(["a", "ab", "abc", "zy"]))
        mx = draw(st.sampled_from([5, 20, 200]))
        s = draw(st.text(alphabet=alpha, min_size=1, max_size=mx))
    elif mode == 1:
        s = draw(st.text(alphabet=string.ascii_lowercase, min_size=1, max_size=8))
    elif mode == 2:
        pat = draw(st.text(alphabet="abc", min_size=1, max_size=4))
        rep = draw(st.integers(1, 40))
        s = (pat * rep)[:200]
    else:
        s = draw(st.text(alphabet=string.ascii_lowercase, min_size=1, max_size=200))
    lim = _limit(s)
    k = draw(st.integers(1, lim))
    return s + "\n" + str(k) + "\n"


def inputs():
    return _gen()
