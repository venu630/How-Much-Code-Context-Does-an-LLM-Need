# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

WORDS = ["dream", "dreamer", "erase", "eraser"]

EXAMPLES = [
    "erasedream\n",
    "dreameraser\n",
    "dreamerer\n",
    "a\n",
    "dream\n",
    "eraser\n",
    "dreamerase\n",
    "dreamdreamerdreameraseeraser\n",
    "dreamer" * 28 + "\n",
    "dreamera\n",
]


@st.composite
def _valid(draw):
    ws = draw(st.lists(st.sampled_from(WORDS), min_size=1, max_size=35))
    return "".join(ws)


@st.composite
def _mutated(draw):
    s = list(draw(_valid()))
    k = draw(st.integers(1, 3))
    for _ in range(k):
        op = draw(st.integers(0, 2))
        if op == 0 and s:
            i = draw(st.integers(0, len(s) - 1))
            s[i] = draw(st.sampled_from("dreamsx"))
        elif op == 1 and len(s) > 1:
            i = draw(st.integers(0, len(s) - 1))
            del s[i]
        else:
            i = draw(st.integers(0, len(s)))
            s.insert(i, draw(st.sampled_from("dreamsx")))
    r = "".join(s)
    return r if r else "a"


@st.composite
def _random(draw):
    alpha = draw(st.sampled_from(["dreams", string.ascii_lowercase]))
    return draw(st.text(alphabet=alpha, min_size=1, max_size=200))


def inputs():
    return st.one_of(_valid(), _mutated(), _random()).map(lambda s: s + "\n")
