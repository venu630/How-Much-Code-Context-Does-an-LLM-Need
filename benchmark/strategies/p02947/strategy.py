# MASK_UNREACHABLE
import itertools
import string
from hypothesis import strategies as st


def _fmt(strs):
    return str(len(strs)) + "\n" + "\n".join(strs) + "\n"


def _perms_of(base, k):
    out = []
    seen = set()
    for p in itertools.permutations(base):
        s = "".join(p)
        if s not in seen:
            seen.add(s)
            out.append(s)
            if len(out) >= k:
                break
    return out


EXAMPLES = [
    "3\nacornistnt\npeanutbomb\nconstraint\n",
    "2\noneplustwo\nninemodsix\n",
    "5\nabaaaaaaaa\noneplustwo\naaaaaaaaba\ntwoplusone\naaaabaaaaa\n",
    "2\naaaaaaaaaa\nzzzzzzzzzz\n",
    "2\nabcdefghij\njihgfedcba\n",
    _fmt(_perms_of("aaaaabbbbb", 200)),
    _fmt(["".join(string.ascii_lowercase[(i + j) % 26] for j in range(10)) for i in range(26)]),
    _fmt(_perms_of("abcdefghij", 100) + _perms_of("klmnopqrst", 100)),
]


@st.composite
def _random_mode(draw):
    alpha = draw(st.sampled_from(["ab", "abc", "abcde", "xyz", string.ascii_lowercase]))
    strs = draw(st.lists(st.text(alphabet=alpha, min_size=10, max_size=10),
                         min_size=2, max_size=200, unique=True))
    return strs


@st.composite
def _perm_mode(draw):
    alpha = draw(st.sampled_from(["ab", "abc", "abcd", string.ascii_lowercase]))
    nbase = draw(st.integers(1, 6))
    seen = set()
    strs = []
    for _ in range(nbase):
        base = draw(st.text(alphabet=alpha, min_size=10, max_size=10))
        k = draw(st.integers(1, 30))
        for _ in range(k):
            p = draw(st.permutations(list(base)))
            s = "".join(p)
            if s not in seen and len(strs) < 200:
                seen.add(s)
                strs.append(s)
    extra = draw(st.lists(st.text(alphabet=string.ascii_lowercase, min_size=10, max_size=10),
                          max_size=10))
    for s in extra:
        if s not in seen and len(strs) < 200:
            seen.add(s)
            strs.append(s)
    for c in string.ascii_lowercase:
        if len(strs) >= 2:
            break
        s = c * 10
        if s not in seen:
            seen.add(s)
            strs.append(s)
    strs = draw(st.permutations(strs))
    return list(strs)


def inputs():
    return st.one_of(_random_mode(), _perm_mode()).map(_fmt)
