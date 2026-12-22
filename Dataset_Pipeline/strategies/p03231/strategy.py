# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "3 2\nacp\nae\n",
    "6 3\nabcdef\nabc\n",
    "15 9\ndnsusrayukuaiia\ndujrunuma\n",
    "1 1\na\na\n",
    "1 1\na\nb\n",
    "4 4\nabcd\nabce\n",
    "6 4\nabcdef\nadxy\n",
    "200 100\n" + ("ab" * 100) + "\n" + ("a" * 100) + "\n",
    "199 200\n" + ("z" * 199) + "\n" + ("z" * 200) + "\n",
    "1 7\nq\nqwertyu\n",
]

LETTERS = "abcdefghijklmnopqrstuvwxyz"


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


@st.composite
def _gen(draw):
    small = draw(st.booleans())
    hi = 10 if small else 200
    n = draw(st.integers(1, hi))
    mode = draw(st.sampled_from(["multiple", "free", "equal"]))
    if mode == "multiple":
        k = draw(st.integers(1, max(1, hi // n)))
        m = n * k
        if draw(st.booleans()):
            n, m = m, n
    elif mode == "equal":
        m = n
    else:
        m = draw(st.integers(1, hi))
    alpha = draw(st.sampled_from(["ab", "abc", LETTERS]))
    consistent = draw(st.booleans())
    if consistent:
        l = n * m // _gcd(n, m)
        pos = {}
        s_chars = []
        for i in range(n):
            p = i * (l // n)
            if p not in pos:
                pos[p] = draw(st.sampled_from(alpha))
            s_chars.append(pos[p])
        t_chars = []
        for j in range(m):
            p = j * (l // m)
            if p not in pos:
                pos[p] = draw(st.sampled_from(alpha))
            t_chars.append(pos[p])
        if draw(st.integers(0, 4)) == 0:
            idx = draw(st.integers(0, n - 1))
            s_chars[idx] = draw(st.sampled_from(LETTERS))
        s = "".join(s_chars)
        t = "".join(t_chars)
    else:
        s = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
        t = draw(st.text(alphabet=alpha, min_size=m, max_size=m))
    return "%d %d\n%s\n%s\n" % (n, m, s, t)


def inputs():
    return _gen()
