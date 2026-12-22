# MASK_UNREACHABLE
import string
from hypothesis import strategies as st

EXAMPLES = [
    "needed\n",
    "atcoder\n",
    "aa\n",
    "ab\n",
    "aba\n",
    "abc\n",
    "abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcab\n",
    "z" * 200 + "\n",
    "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzz\n",
]


@st.composite
def _balanced(draw):
    # string where every window of 3 has distinct letters
    n = draw(st.integers(min_value=2, max_value=200))
    letters = string.ascii_lowercase
    s = [draw(st.sampled_from(letters))]
    while len(s) < n:
        banned = set(s[-2:])
        choices = [c for c in letters if c not in banned]
        s.append(draw(st.sampled_from(choices)))
    return "".join(s) + "\n"


@st.composite
def _random(draw):
    k = draw(st.integers(min_value=1, max_value=26))
    alpha = string.ascii_lowercase[:k]
    s = draw(st.text(alphabet=alpha, min_size=2, max_size=200))
    return s + "\n"


@st.composite
def _balanced_with_defect(draw):
    base = draw(_balanced()).strip()
    if len(base) < 2:
        return base + "\n"
    i = draw(st.integers(min_value=1, max_value=len(base) - 1))
    lst = list(base)
    lst[i] = lst[i - 1]
    return "".join(lst) + "\n"


def inputs():
    return st.one_of(_random(), _balanced(), _balanced_with_defect())
