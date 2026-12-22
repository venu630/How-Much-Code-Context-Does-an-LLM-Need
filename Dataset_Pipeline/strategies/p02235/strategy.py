import string
from hypothesis import strategies as st

EXAMPLES = [
    "3\nabcbdab\nbdcaba\nabc\nabc\nabc\nbc\n",
    "1\na\na\n",
    "1\na\nb\n",
    "2\nA\na\nZz\nzZ\n",
    "1\n" + "a" * 200 + "\n" + "a" * 200 + "\n",
    "1\n" + "ab" * 100 + "\n" + "ba" * 100 + "\n",
    "1\n" + "abcdefghijklmnopqrstuvwxyz" * 7 + "\n" + "zyxwvutsrqponmlkjihgfedcba" * 7 + "\n",
    "3\nxyz\nabc\naaaa\na\nb\nbbbbbbbb\n",
    "1\nABCBDAB\nBDCABA\n",
]


@st.composite
def _dataset(draw):
    choice = draw(st.integers(0, 3))
    if choice == 0:
        alpha = "ab"
    elif choice == 1:
        alpha = "abc"
    elif choice == 2:
        alpha = string.ascii_lowercase
    else:
        alpha = string.ascii_letters
    big = draw(st.booleans())
    maxlen = 200 if big else 15
    x = draw(st.text(alphabet=alpha, min_size=1, max_size=maxlen))
    y = draw(st.text(alphabet=alpha, min_size=1, max_size=maxlen))
    return x, y


@st.composite
def _inputs(draw):
    q = draw(st.integers(1, 8))
    ds = [draw(_dataset()) for _ in range(q)]
    lines = [str(q)]
    for x, y in ds:
        lines.append(x)
        lines.append(y)
    return "\n".join(lines) + "\n"


def inputs():
    return _inputs()
