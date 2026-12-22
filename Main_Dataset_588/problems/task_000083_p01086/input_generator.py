import string
from hypothesis import strategies as st

SECTIONS = [5, 7, 5, 7, 7]


def _word(length, ch="a"):
    return ch * length


@st.composite
def _composition(draw, target):
    # Split target into word lengths, each between 1 and 10.
    parts = []
    rem = target
    while rem > 0:
        mode = draw(st.integers(0, 3))
        if mode == 0:
            x = rem
        elif mode == 1:
            x = 1
        else:
            x = draw(st.integers(1, min(rem, 10)))
        parts.append(x)
        rem -= x
    return parts


@st.composite
def _letters_word(draw, length):
    return draw(st.text(alphabet=string.ascii_lowercase, min_size=length, max_size=length))


@st.composite
def _dataset(draw):
    phrase = []
    for t in SECTIONS:
        phrase.extend(draw(_composition(t)))
    room = 40 - len(phrase)
    pre = draw(st.integers(0, room))
    suf = draw(st.integers(0, room - pre))
    small = draw(st.booleans())
    hi = 4 if small else 10
    pre_l = [draw(st.integers(1, hi)) for _ in range(pre)]
    suf_l = [draw(st.integers(1, hi)) for _ in range(suf)]
    lens = pre_l + phrase + suf_l
    words = [draw(_letters_word(l)) for l in lens]
    return str(len(words)) + "\n" + "\n".join(words) + "\n"


@st.composite
def _all(draw):
    k = draw(st.integers(1, 4))
    ds = [draw(_dataset()) for _ in range(k)]
    return "".join(ds) + "0\n"


def inputs():
    return _all()


SAMPLE = """9
do
the
best
and
enjoy
today
at
acm
icpc
14
oh
yes
by
far
it
is
wow
so
bad
to
me
you
know
hey
15
abcde
fghijkl
mnopq
rstuvwx
yzz
abcde
fghijkl
mnopq
rstuvwx
yz
abcde
fghijkl
mnopq
rstuvwx
yz
0
"""


def _mk(lens):
    words = [_word(l, string.ascii_lowercase[i % 26]) for i, l in enumerate(lens)]
    return str(len(lens)) + "\n" + "\n".join(words) + "\n"


EXAMPLES = [
    SAMPLE,
    _mk([5, 7, 5, 7, 7]) + "0\n",
    _mk([1] * 31) + "0\n",
    _mk([10] * 9 + [1] * 31) + "0\n",
    _mk([1] * 40) + "0\n",
    _mk([1] * 31 + [10] * 9) + "0\n",
    _mk([3, 2, 7, 5, 7, 7, 10, 10]) + _mk([6, 5, 7, 5, 7, 7]) + "0\n",
    _mk([2, 3, 4, 3, 5, 3, 4, 3, 4, 7]) + "0\n",
]
