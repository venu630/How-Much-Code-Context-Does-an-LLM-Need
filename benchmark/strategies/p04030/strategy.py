# MASK_UNREACHABLE
from hypothesis import strategies as st


def _simulate(s):
    out = []
    for c in s:
        if c == 'B':
            if out:
                out.pop()
        else:
            out.append(c)
    return ''.join(out)


EXAMPLES = [
    "01B0\n",
    "0BB1\n",
    "0\n",
    "1\n",
    "B1\n",
    "BBBBBBBBB0\n",
    "0101010101\n",
    "01B1B0BB11\n",
    "11111BBBB0\n",
    "B0B1BB0011\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=10))
    weights = draw(st.sampled_from(["01B", "01BB", "001B", "01BBB", "B01"]))
    chars = draw(st.lists(st.sampled_from(list(weights)), min_size=n, max_size=n))
    s = ''.join(chars)
    if _simulate(s) == '':
        last = draw(st.sampled_from(['0', '1']))
        s = s[:-1] + last
        if _simulate(s) == '':
            s = last
    return s + "\n"


def inputs():
    return _gen()
