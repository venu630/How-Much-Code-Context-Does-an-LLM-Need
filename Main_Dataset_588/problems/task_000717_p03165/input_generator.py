import string
from hypothesis import strategies as st

EXAMPLES = [
    "axyb\nabyxb\n",
    "aa\nxayaz\n",
    "a\nz\n",
    "abracadabra\navadakedavra\n",
    "a\na\n",
    "ab\nba\n",
    "abcabcabc\ncba\n",
    ("ab" * 100) + "\n" + ("ba" * 100) + "\n",
    ("a" * 200) + "\n" + ("a" * 150) + "\n",
    "zzzz\nyyyy\n",
]


@st.composite
def _pair(draw):
    k = draw(st.sampled_from([1, 2, 3, 4, 26]))
    alpha = string.ascii_lowercase[:k] if draw(st.booleans()) else "".join(
        draw(st.permutations(list(string.ascii_lowercase)))[:k])
    maxlen = draw(st.sampled_from([5, 20, 200]))
    s = draw(st.text(alphabet=alpha, min_size=1, max_size=maxlen))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        t = draw(st.text(alphabet=alpha, min_size=1, max_size=maxlen))
    elif mode == 1:
        # t built from a subsequence of s with noise inserted
        keep = draw(st.lists(st.booleans(), min_size=len(s), max_size=len(s)))
        sub = [c for c, kp in zip(s, keep) if kp]
        out = []
        for c in sub:
            out.append(draw(st.text(alphabet=string.ascii_lowercase, max_size=2)))
            out.append(c)
        out.append(draw(st.text(alphabet=string.ascii_lowercase, max_size=2)))
        t = "".join(out)[:200]
        if not t:
            t = draw(st.sampled_from(list(alpha)))
    else:
        t = draw(st.text(alphabet=string.ascii_lowercase, min_size=1, max_size=maxlen))
    if draw(st.booleans()):
        s, t = t, s
    return s + "\n" + t + "\n"


def inputs():
    return _pair()
