import string
from hypothesis import strategies as st

LET = string.ascii_lowercase


def _runs_ok(S, T):
    d1 = {}
    d2 = {}
    for s, t in zip(S, T):
        if t not in d1:
            d1[t] = s
        if s not in d1:
            d2[s] = t
        if d1[t] != s:
            return True
        if s not in d2:
            return False
        if d2[s] != t:
            return True
    return True


def _fix(S, T):
    if _runs_ok(S, T):
        return S, T
    S2 = "".join(LET[(ord(c) - 97) % 13] for c in S)
    T2 = "".join(LET[(ord(c) - 97) % 13 + 13] for c in T)
    return S2, T2


EXAMPLES = [
    "chokudai\nredcoder\n",
    "a\nb\n",
    "ab\nnn\n",
    "aa\nnm\n",
    "abcabc\nxyzxyz\n",
    "aab\nzzz\n",
    "abcdefghijklm\nnopqrstuvwxyz\n",
    "abc" * 60 + "\n" + "xyz" * 60 + "\n",
    "abcab" * 40 + "\n" + "nopnq" * 40 + "\n",
]


@st.composite
def _gen(draw):
    n = draw(st.integers(1, 200))
    mode = draw(st.integers(0, 3))
    k = draw(st.integers(1, 26))
    alpha = LET[:k]
    S = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
    if mode == 0:
        # injective relabeling -> Yes
        perm = draw(st.permutations(list(LET)))
        T = "".join(perm[ord(c) - 97] for c in S)
    elif mode == 1:
        # relabeling then mutations -> likely No
        perm = draw(st.permutations(list(LET)))
        T = list(perm[ord(c) - 97] for c in S)
        m = draw(st.integers(1, 3))
        for _ in range(m):
            i = draw(st.integers(0, n - 1))
            T[i] = draw(st.sampled_from(LET))
        T = "".join(T)
    elif mode == 2:
        # disjoint alphabets, possibly non-injective map
        S = "".join(LET[(ord(c) - 97) % 13] for c in S)
        kk = draw(st.integers(1, 13))
        mp = draw(st.lists(st.integers(0, kk - 1), min_size=13, max_size=13))
        T = list(LET[13 + mp[ord(c) - 97]] for c in S)
        if draw(st.booleans()):
            i = draw(st.integers(0, n - 1))
            T[i] = LET[13 + draw(st.integers(0, 12))]
        T = "".join(T)
    else:
        k2 = draw(st.integers(1, 26))
        T = draw(st.text(alphabet=LET[26 - k2:], min_size=n, max_size=n))
    S, T = _fix(S, T)
    return S + "\n" + T + "\n"


def inputs():
    return _gen()
