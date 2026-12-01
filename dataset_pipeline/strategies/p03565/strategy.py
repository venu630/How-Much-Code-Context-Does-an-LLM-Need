import string
from hypothesis import strategies as st

EXAMPLES = [
    "?tc????\ncoder\n",
    "??p??d??\nabc\n",
    "?\na\n",
    "a\nb\n",
    "a\nab\n",
    "?" * 50 + "\n" + "z" * 50 + "\n",
    "?" * 50 + "\n" + "b\n",
    "ab?ab?ab?\naba\n",
    "abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcab\nzzzz\n",
    "zz??zz\nz\n",
]


@st.composite
def _matched(draw):
    alpha = draw(st.sampled_from(["ab", "abc", string.ascii_lowercase]))
    n = draw(st.integers(1, 50))
    m = draw(st.integers(1, n))
    t = draw(st.text(alphabet=alpha, min_size=m, max_size=m))
    pos = draw(st.integers(0, n - m))
    qprob = draw(st.integers(0, 10))
    chars = []
    for _ in range(n):
        if draw(st.integers(0, 9)) < qprob:
            chars.append("?")
        else:
            chars.append(draw(st.sampled_from(alpha)))
    for k in range(m):
        if draw(st.integers(0, 9)) < qprob:
            chars[pos + k] = "?"
        else:
            chars[pos + k] = t[k]
    return "".join(chars) + "\n" + t + "\n"


@st.composite
def _random(draw):
    alpha = draw(st.sampled_from(["a?", "ab?", "abc?", string.ascii_lowercase + "?"]))
    s = draw(st.text(alphabet=alpha, min_size=1, max_size=50))
    talpha = alpha.replace("?", "")
    t = draw(st.text(alphabet=talpha, min_size=1, max_size=50))
    return s + "\n" + t + "\n"


def inputs():
    return st.one_of(_matched(), _matched(), _matched(), _random())
