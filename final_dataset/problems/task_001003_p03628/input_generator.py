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
            s1.append(a + a)
            s2.append(c + c)
    s1 = "".join(s1)
    s2 = "".join(s2)
    return "%d\n%s\n%s\n" % (len(s1), s1, s2)


@st.composite
def _gen(draw):
    target = draw(st.one_of(st.integers(1, 6), st.integers(1, 52), st.just(52)))
    p_v = draw(st.sampled_from([0.0, 0.2, 0.5, 0.8, 1.0]))
    blocks = []
    total = 0
    while total < target:
        rem = target - total
        if rem == 1:
            b = 'V'
        else:
            if p_v == 0.0:
                b = 'H'
            elif p_v == 1.0:
                b = 'V'
            else:
                b = draw(st.sampled_from(['V', 'H']))
        blocks.append(b)
        total += 1 if b == 'V' else 2
    letters = draw(st.permutations(list(LETTERS)))
    return build(blocks, letters)


def inputs():
    return _gen()


EXAMPLES = [
    "3\naab\nccb\n",
    "1\nZ\nZ\n",
    "52\nRvvttdWIyyPPQFFZZssffEEkkaSSDKqcibbeYrhAljCCGGJppHHn\nRLLwwdWIxxNNQUUXXVVMMooBBaggDKqcimmeYrhAljOOTTJuuzzn\n",
    build(['V'] * 52, LETTERS),
    build(['H'] * 26, LETTERS),
    "2\naa\nbb\n",
    "2\nab\nab\n",
    build(['V', 'H', 'H', 'V', 'V', 'H', 'V'], LETTERS),
    build(['H', 'V', 'H', 'V', 'H', 'H', 'V', 'V'], LETTERS[::-1]),
]
