# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "4\nhoge\nenglish\nhoge\nenigma\n",
    "9\nbasic\nc\ncpp\nphp\npython\nnadesico\nocaml\nlua\nassembly\n",
    "8\na\naa\naaa\naaaa\naaaaa\naaaaaa\naaa\naaaaaaa\n",
    "3\nabc\narc\nagc\n",
    "2\na\nb\n",
    "2\na\na\n",
    "2\nab\nba\n",
    "3\nzzzzzzzzzz\nzz\nz\n",
]

LOW = string.ascii_lowercase


@st.composite
def _chain(draw, n):
    words = []
    used = set()
    prev = None
    for _ in range(n):
        for _attempt in range(20):
            length = draw(st.integers(1, 10))
            if prev is None:
                w = draw(st.text(alphabet=LOW, min_size=length, max_size=length))
            else:
                rest = draw(st.text(alphabet=LOW, min_size=length - 1, max_size=length - 1))
                w = prev + rest
            if w not in used:
                break
        words.append(w)
        used.add(w)
        prev = w[-1]
    return words


@st.composite
def _gen(draw):
    n = draw(st.integers(2, 100))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        words = draw(st.lists(st.text(alphabet=LOW, min_size=1, max_size=10), min_size=n, max_size=n))
    else:
        words = draw(_chain(n))
        if mode == 2:
            # introduce a duplicate
            i = draw(st.integers(1, n - 1))
            j = draw(st.integers(0, i - 1))
            words[i] = words[j]
        elif mode == 3:
            # break the chain at one position
            i = draw(st.integers(1, n - 1))
            length = draw(st.integers(1, 10))
            words[i] = draw(st.text(alphabet=LOW, min_size=length, max_size=length))
    return str(n) + "\n" + "\n".join(words) + "\n"


def inputs():
    return _gen()
