import string
from hypothesis import strategies as st

ALNUM = string.ascii_letters + string.digits

EXAMPLES = [
    "aabaaa\n4\naa\nba\nbb\nxyz\n",
    "a\n1\na\n",
    "a\n3\nb\naa\nA\n",
    "abababababab\n5\nabab\nbaba\naba\nbb\nababababababa\n",
    "aaaaaaaaaaaaaaaaaaaa\n3\naaaa\nab\naaaaaaaaaaaaaaaaaaaaa\n",
    "mississippi\n6\nissi\nssippi\nmiss\nsip\nppi\nx\n",
    "abcabcabdabcabcabd0909Zz\n5\nabd\n09\nZz\ncabca\nzZ\n",
    "baabaabaabbaabaab\n4\naab\nbba\nbaabb\naaa\n",
    "9876543210\n3\n0\n543\n9876543210\n",
    "abracadabraabracadabra\n4\ncad\nraab\nabracadabra\ndabraa\n",
]


@st.composite
def _gen(draw):
    kind = draw(st.integers(0, 3))
    if kind == 0:
        alpha = draw(st.sampled_from(["ab", "abc", "a", "01", "aB"]))
    elif kind == 1:
        alpha = draw(st.sampled_from(["ab", "abc"]))
    else:
        alpha = "".join(draw(st.lists(st.sampled_from(ALNUM), min_size=1,
                                      max_size=8, unique=True)))
    if kind == 1:
        # periodic-ish strings for deeper recursion
        unit = draw(st.text(alphabet=alpha, min_size=1, max_size=5))
        reps = draw(st.integers(1, 40))
        T = (unit * reps)[:200]
        extra = draw(st.text(alphabet=alpha, min_size=0, max_size=5))
        T = (T + extra)[:200]
    else:
        T = draw(st.text(alphabet=alpha, min_size=1, max_size=200))
    q = draw(st.integers(1, 30))
    pats = []
    for _ in range(q):
        c = draw(st.integers(0, 2))
        if c == 0:
            i = draw(st.integers(0, len(T) - 1))
            j = draw(st.integers(i + 1, len(T)))
            p = T[i:j]
        elif c == 1:
            p = draw(st.text(alphabet=alpha, min_size=1, max_size=10))
        else:
            p = draw(st.text(alphabet=ALNUM, min_size=1, max_size=10))
        pats.append(p[:1000])
    return T + "\n" + str(q) + "\n" + "\n".join(pats) + "\n"


def inputs():
    return _gen()
