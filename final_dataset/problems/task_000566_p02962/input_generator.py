import hypothesis.strategies as st

EXAMPLES = [
    "abcabab\nab\n",
    "aa\naaaaaaa\n",
    "aba\nbaaab\n",
    "a\na\n",
    "a\nb\n",
    "ab\nba\n",
    "abab\nab\n",
    "aab\nab\n",
    "abcabc\ncabcabcab\n",
    "a" * 199 + "b\n" + "a\n",
    "ab" * 100 + "\n" + "ba" * 100 + "\n",
]


def _word(alpha, lo, hi):
    return st.text(alphabet=alpha, min_size=lo, max_size=hi)


@st.composite
def inputs_impl(draw):
    alpha = draw(st.sampled_from(["a", "ab", "abc", "abcd", "abcdefghijklmnopqrstuvwxyz"]))
    mode = draw(st.integers(0, 5))
    if mode == 0:
        # random strings
        s = draw(_word(alpha, 1, 30))
        t = draw(_word(alpha, 1, 30))
    elif mode == 1:
        # infinite case: s = p^a, t = rot(p)^b
        p = draw(_word(alpha, 1, 8))
        a = draw(st.integers(1, max(1, 200 // len(p))))
        b = draw(st.integers(1, max(1, 200 // len(p))))
        r = draw(st.integers(0, len(p) - 1))
        q = p[r:] + p[:r]
        s = p * a
        t = q * b
    elif mode == 2:
        # t substring of s repeated
        s = draw(_word(alpha, 1, 40))
        ss = s * 3
        i = draw(st.integers(0, len(s) - 1))
        L = draw(st.integers(1, len(ss) - i))
        t = ss[i:i + L]
    elif mode == 3:
        # s mostly periodic with t, with perturbation
        t = draw(_word(alpha, 1, 6))
        reps = draw(st.integers(1, 20))
        pre = draw(_word(alpha, 0, 5))
        suf = draw(_word(alpha, 0, 5))
        s = pre + t * reps + suf
    elif mode == 4:
        # infinite-ish: s, t built from same primitive, with possible break
        p = draw(_word(alpha, 1, 5))
        s = p * draw(st.integers(1, 30))
        t = p * draw(st.integers(1, 30))
        if draw(st.booleans()):
            c = draw(st.sampled_from(list(alpha)))
            pos = draw(st.integers(0, len(t) - 1))
            t = t[:pos] + c + t[pos + 1:]
    else:
        # larger random
        s = draw(_word(alpha, 1, 200))
        t = draw(_word(alpha, 1, 200))
    s = s[:200]
    t = t[:200]
    if not s:
        s = "a"
    if not t:
        t = "a"
    # bias: make t[0] appear in s
    if t[0] not in s and draw(st.integers(0, 3)) > 0:
        t = draw(st.sampled_from(list(s))) + t[1:]
    return s + "\n" + t + "\n"


def inputs():
    return inputs_impl()
