# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "xabxa\n",
    "ab\n",
    "a\n",
    "oxxx\n",
    "x\n",
    "xxxxxxxxxx\n",
    "abcba\n",
    "xaxbxcxbxxa\n",
    "x" * 100 + "a" + "y" * 99 + "\n",
    "abcxdefgfedxxcbxa\n",
]


@st.composite
def _pal_with_x(draw):
    # build a palindrome over non-x letters, then insert x's
    alpha = draw(st.sampled_from(["ab", "abc", "ay", "abcdefghijklmnopqrstuvwyz"]))
    half = draw(st.lists(st.sampled_from(alpha), min_size=0, max_size=60))
    mid = draw(st.lists(st.sampled_from(alpha), min_size=0, max_size=1))
    core = half + mid + half[::-1]
    # optionally mutate to break palindromicity
    if core and draw(st.booleans()) and draw(st.booleans()):
        idx = draw(st.integers(0, len(core) - 1))
        core[idx] = draw(st.sampled_from(alpha))
    res = list(core)
    k = draw(st.integers(0, 40))
    for _ in range(k):
        pos = draw(st.integers(0, len(res)))
        res.insert(pos, "x")
    if not res:
        res = ["x"]
    return "".join(res)


@st.composite
def _random_str(draw):
    alpha = draw(st.sampled_from(["x", "xa", "xab", "ax", "abc", "abcdefghijklmnopqrstuvwxyz"]))
    s = draw(st.text(alphabet=alpha, min_size=1, max_size=200))
    return s


def inputs():
    return st.one_of(_pal_with_x(), _random_str()).map(lambda s: s + "\n")
