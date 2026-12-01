import string
from hypothesis import strategies as st

EXAMPLES = [
    "eel\n",
    "ataatmma\n",
    "snuke\n",
    "a\n",
    "aa\n",
    "ab\n",
    "a" * 100 + "b" * 100 + "\n",
    string.ascii_lowercase + string.ascii_lowercase[::-1] + "\n",
    string.ascii_lowercase * 2 + "z\n",
    "zyxzyxzyxa" * 10 + "aaxyzxyzxyz" * 10 + "q\n",
]

letters_small = st.sampled_from("abc")
letters_all = st.sampled_from(string.ascii_lowercase)


@st.composite
def palindromable(draw):
    alpha = draw(st.one_of(letters_small, st.sampled_from("ab"), letters_all).flatmap(
        lambda _: st.sampled_from([letters_small, letters_all, st.sampled_from("ab")])))
    half = draw(st.lists(alpha, min_size=0, max_size=100))
    odd = draw(st.booleans()) or len(half) == 0
    chars = half + half
    if odd:
        chars.append(draw(alpha))
    perm = draw(st.permutations(chars))
    return "".join(perm) + "\n"


@st.composite
def random_string(draw):
    alpha = draw(st.sampled_from([letters_small, letters_all, st.sampled_from("ab")]))
    s = draw(st.lists(alpha, min_size=1, max_size=200))
    return "".join(s) + "\n"


@st.composite
def near_palindromable(draw):
    # palindromable string with one character altered
    base = draw(palindromable()).rstrip("\n")
    lst = list(base)
    i = draw(st.integers(0, len(lst) - 1))
    lst[i] = draw(letters_all)
    return "".join(lst) + "\n"


def inputs():
    return st.one_of(
        palindromable(),
        palindromable(),
        palindromable(),
        random_string(),
        near_palindromable(),
    )
