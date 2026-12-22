from hypothesis import strategies as st
import string

EXAMPLES = [
    "3\nabcxyx\ncyx\nabc\n",
    "6\nb\na\nabc\nc\nd\nab\n",
    "2\na\nb\n",
    "2\nab\na\n",
    "2\nab\nb\n",
    "12\n" + "\n".join("a" * i for i in range(1, 13)) + "\n",
    "8\nabcabcab\nacabcab\nbcabcab\ncab\nab\nb\nzzzz\naab\n",
    "10\nab\nba\naa\nbb\na\nb\naab\nabb\nbab\nbba\n",
    "5\nqwertyuiopas\nwertyuiopas\nqertyuiopas\nas\ns\n",
]


def _derive(base, choices):
    s = base
    for c in choices:
        if len(s) <= 1:
            break
        if c:
            s = s[1:]
        else:
            s = s[0] + s[2:]
    return s


@st.composite
def _gen(draw):
    alpha_choice = draw(st.sampled_from(["a", "ab", "abc", "abcd", string.ascii_lowercase]))
    letters = st.sampled_from(alpha_choice)
    mode = draw(st.integers(0, 2))
    strs = []
    seen = set()

    def add(s):
        if s and s not in seen:
            seen.add(s)
            strs.append(s)

    if mode == 0:
        # purely random strings
        lst = draw(st.lists(st.text(alphabet=letters, min_size=1, max_size=12),
                            min_size=2, max_size=30))
        for s in lst:
            add(s)
    else:
        nb = draw(st.integers(1, 4))
        for _ in range(nb):
            base = draw(st.text(alphabet=letters, min_size=1, max_size=14))
            add(base)
            nd = draw(st.integers(0, 8))
            for _ in range(nd):
                ch = draw(st.lists(st.booleans(), min_size=0, max_size=13))
                add(_derive(base, ch))
        extra = draw(st.lists(st.text(alphabet=letters, min_size=1, max_size=8),
                              min_size=0, max_size=8))
        for s in extra:
            add(s)
    # ensure at least two distinct strings
    filler = ["a", "b", "ab", "ba", "aa", "bb", "abc", "z"]
    i = 0
    while len(strs) < 2:
        add(filler[i])
        i += 1
    strs = strs[:40]
    order = draw(st.permutations(strs))
    return str(len(order)) + "\n" + "\n".join(order) + "\n"


def inputs():
    return _gen()
