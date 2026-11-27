import hypothesis.strategies as st
import string

EXAMPLES = [
    "abcde\n3\nreplace 1 3 xyz\nreverse 0 2\nprint 1 4\n",
    "xyz\n3\nprint 0 2\nreplace 0 2 abc\nprint 0 2\n",
    "a\n1\nprint 0 0\n",
    "a\n3\nreverse 0 0\nreplace 0 0 z\nprint 0 0\n",
    "abcdefghij\n4\nreverse 0 9\nprint 0 9\nreplace 9 9 q\nprint 5 9\n",
    "z" * 1000 + "\n3\nreplace 0 4 abcde\nreverse 0 999\nprint 990 999\n",
    "ab\n5\nreverse 0 1\nprint 0 1\nreverse 1 1\nreplace 0 1 cd\nprint 1 1\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(1, 5), st.integers(1, 50), st.integers(1, 300)))
    alpha = draw(st.sampled_from(["ab", "abc", string.ascii_lowercase]))
    s = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
    q = draw(st.integers(1, 100))
    lines = []
    for _ in range(q):
        kind = draw(st.sampled_from(["print", "reverse", "replace"]))
        a = draw(st.integers(0, n - 1))
        b = draw(st.integers(a, min(n - 1, a + draw(st.sampled_from([0, 3, 20, n])))))
        if kind == "replace":
            p = draw(st.text(alphabet=alpha, min_size=b - a + 1, max_size=b - a + 1))
            lines.append("replace %d %d %s" % (a, b, p))
        else:
            lines.append("%s %d %d" % (kind, a, b))
    return s + "\n" + str(q) + "\n" + "\n".join(lines) + "\n"


def inputs():
    return _gen()
