import string
from hypothesis import strategies as st

EXAMPLES = [
    "needed\n",
    "atcoder\n",
    "aa\n",
    "ab\n",
    "aba\n",
    "abcdefghijklmnopqrstuvwxyz\n",
    "zz\n",
    "ababababababababababab\n",
    "abcdefghijklmnopqrstuvwxyzz\n",
    "a" * 200 + "\n",
]


@st.composite
def _no_adjacent(draw, alphabet):
    n = draw(st.integers(2, 200))
    res = [draw(st.sampled_from(alphabet))]
    for _ in range(n - 1):
        choices = [c for c in alphabet if c != res[-1]]
        res.append(draw(st.sampled_from(choices)))
    return "".join(res)


@st.composite
def _with_inserted(draw):
    # base without adjacent duplicates, then plant one pattern somewhere
    base = draw(_no_adjacent(string.ascii_lowercase))
    c = draw(st.sampled_from(string.ascii_lowercase))
    other = draw(st.sampled_from([x for x in string.ascii_lowercase if x != c]))
    pat = draw(st.sampled_from([c + c, c + other + c]))
    pos = draw(st.integers(0, len(base)))
    s = base[:pos] + pat + base[pos:]
    return s[:200] if len(s) > 200 else s


@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 4))
    if kind == 0:
        alpha = draw(st.sampled_from(["ab", "abc", "xyz", "az", string.ascii_lowercase]))
        s = draw(st.text(alphabet=alpha, min_size=2, max_size=200))
    elif kind == 1:
        alpha = draw(st.sampled_from(["ab", "abc", "pqrs", string.ascii_lowercase]))
        s = draw(_no_adjacent(alpha))
    elif kind == 2:
        s = draw(_with_inserted())
    elif kind == 3:
        s = draw(st.text(alphabet=string.ascii_lowercase, min_size=2, max_size=6))
    else:
        c = draw(st.sampled_from(string.ascii_lowercase))
        n = draw(st.integers(2, 200))
        s = c * n
    if len(s) < 2:
        s = s + "ab"
    return s + "\n"


def inputs():
    return _gen()
