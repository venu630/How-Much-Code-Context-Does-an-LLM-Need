import string
from hypothesis import strategies as st

EXAMPLES = [
    "contest\nson\n",
    "contest\nprogramming\n",
    "contest\nsentence\n",
    "a\na\n",
    "a\n" + "a" * 200 + "\n",
    "ab\nbababababa\n",
    "abc\nd\n",
    "ab" * 100 + "\n" + "ba" * 100 + "\n",
    "abcdefghijklmnopqrstuvwxyz\n" + "zyxwvutsrqponmlkjihgfedcba" * 7 + "\n",
    "aab\nbbbaaabba\n",
]


@st.composite
def _gen(draw):
    k = draw(st.integers(min_value=1, max_value=26))
    alpha = draw(st.sampled_from([
        string.ascii_lowercase[:k],
        "ab", "abc", "a", "xyz",
    ]))
    n = draw(st.integers(min_value=1, max_value=200))
    s = "".join(draw(st.lists(st.sampled_from(alpha), min_size=n, max_size=n)))
    m = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=9))
    if mode == 0:
        pool = string.ascii_lowercase
    else:
        pool = sorted(set(s))
    t = "".join(draw(st.lists(st.sampled_from(pool), min_size=m, max_size=m)))
    return s + "\n" + t + "\n"


def inputs():
    return _gen()
