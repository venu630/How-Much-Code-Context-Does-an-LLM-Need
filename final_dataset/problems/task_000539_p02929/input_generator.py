import string
from hypothesis import strategies as st

EXAMPLES = [
    "2\nBWWB\n",
    "4\nBWBBWWWB\n",
    "5\nWWWWWWWWWW\n",
    "1\nBB\n",
    "1\nBW\n",
    "1\nWB\n",
    "3\nBBBBBB\n",
    "3\nBWBWBB\n",
    "100\n" + "BW" * 99 + "WB" + "\n",
    "100\n" + "B" * 200 + "\n",
]


def _from_brackets(seq):
    l = 0
    out = []
    for c in seq:
        if c == 'L':
            out.append('B' if l % 2 == 0 else 'W')
            l += 1
        else:
            out.append('B' if l % 2 == 1 else 'W')
            l -= 1
    return "".join(out)


@st.composite
def _valid(draw, n):
    # random balanced bracket sequence of length 2n
    choices = draw(st.lists(st.booleans(), min_size=4 * n, max_size=4 * n))
    seq = []
    opened = 0
    closed = 0
    k = 0
    while len(seq) < 2 * n:
        can_open = opened < n
        can_close = closed < opened
        if can_open and can_close:
            b = choices[k % len(choices)]
            k += 1
            if b:
                seq.append('L'); opened += 1
            else:
                seq.append('R'); closed += 1
        elif can_open:
            seq.append('L'); opened += 1
        else:
            seq.append('R'); closed += 1
    return _from_brackets(seq)


@st.composite
def inputs(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 100)))
    mode = draw(st.integers(0, 9))
    if mode < 5:
        s = draw(_valid(n))
    elif mode < 9:
        mid = draw(st.text(alphabet="BW", min_size=2 * n - 2, max_size=2 * n - 2))
        s = "B" + mid + "B" if n >= 1 else "BB"
        if n == 1:
            s = "BB"
    else:
        s = draw(st.text(alphabet="BW", min_size=2 * n, max_size=2 * n))
    return f"{n}\n{s}\n"
