# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "aabbaa\n",
    "aaaccacabaababc\n",
    "a\n",
    "aa\n",
    "ab\n",
    "aaa\n",
    "a" * 200 + "\n",
    "ab" * 100 + "\n",
    "aabbaabbccddeeaaaabbbb\n",
    "abcdefghijklmnopqrstuvwxyz\n",
]


@st.composite
def _runs(draw):
    alpha = draw(st.sampled_from(["ab", "abc", "a", "abcdefghijklmnopqrstuvwxyz"]))
    k = draw(st.integers(min_value=1, max_value=40))
    parts = []
    total = 0
    for _ in range(k):
        ch = draw(st.sampled_from(list(alpha)))
        ln = draw(st.integers(min_value=1, max_value=6))
        if total + ln > 200:
            break
        parts.append(ch * ln)
        total += ln
    if not parts:
        parts = ["a"]
    return "".join(parts) + "\n"


@st.composite
def _plain(draw):
    alpha = draw(st.sampled_from(["ab", "abc", "abcdefghijklmnopqrstuvwxyz"]))
    s = draw(st.text(alphabet=alpha, min_size=1, max_size=200))
    return s + "\n"


def inputs():
    return st.one_of(_runs(), _plain())
