import string
from hypothesis import strategies as st

LETTERS = string.ascii_lowercase + string.ascii_uppercase


def build(blocks, letters):
    s1 = []
    s2 = []
    k = 0
    for b in blocks:
        if b == 'V':
            c = letters[k]
            k += 1
            s1.append(c)
            s2.append(c)
        else:
            a = letters[k]
            c = letters[k + 1]
            k += 2
            s1.append(a * 2)
            s2.append(c * 2)
    s1 = "".join(s1)
    s2 = "".join(s2)
    return "%d\n%s\n%s\n" % (len(s1), s1, s2)


EXAMPLES = [
    "3\naab\nccb\n",
    "1\nZ\nZ\n",
    "52\nRvvttdWIyyPPQFFZZssffEEkkaSSDKqcibbeYrhAljCCGGJppHHn\nRLLwwdWIxxNNQUUXXVVMMooBBaggDKqcimmeYrhAljOOTTJuuzzn\n",
    "2\naa\nbb\n",
    "4\naabb\nccdd\n",
    build(['H', 'V', 'H', 'H', 'V'], LETTERS),
    build(['V', 'H', 'V', 'V', 'H'], LETTERS),
    build(['V'] * 52, LETTERS),
    build(['H'] * 26, LETTERS),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=1, max_value=52))
    pH = draw(st.sampled_from([0.0, 0.3, 0.5, 0.7, 0.9, 1.0]))
    blocks = []
    width = 0
    while width < n:
        rem = n - width
        if rem >= 2:
            # decide H with bias
            r = draw(st.integers(min_value=0, max_value=99))
            if r < int(pH * 100):
                blocks.append('H')
                width += 2
                continue
        blocks.append('V')
        width += 1
    cnt = sum(1 if b == 'V' else 2 for b in blocks)
    letters = draw(st.permutations(list(LETTERS)))
    letters = letters[:cnt]
    return build(blocks, letters)


def inputs():
    return _gen()
