# MASK_UNREACHABLE
import hypothesis.strategies as st
import string

EXAMPLES = [
    "a\n4\n2 1 p\n1\n2 2 c\n1\n",
    "a\n6\n2 2 a\n2 1 b\n1\n2 2 c\n1\n1\n",
    "y\n1\n2 1 x\n",
    "z\n1\n1\n",
    "abc\n3\n1\n1\n1\n",
    "ab\n5\n2 1 a\n2 1 b\n2 2 c\n2 2 d\n2 1 e\n",
    "q" * 150 + "\n" + "200\n" + "".join(("1\n" if i % 3 == 0 else "2 %d %s\n" % (1 + i % 2, "abcxyz"[i % 6])) for i in range(200)),
    "abcdefghijklmnopqrstuvwxyz\n4\n1\n2 2 z\n1\n2 1 a\n",
]

letters = string.ascii_lowercase


@st.composite
def _gen(draw):
    alpha = draw(st.sampled_from([letters, "ab", "a", "xyz"]))
    s = draw(st.text(alphabet=alpha, min_size=1, max_size=draw(st.sampled_from([1, 5, 50, 150]))))
    q = draw(st.integers(min_value=1, max_value=draw(st.sampled_from([1, 5, 30, 200]))))
    lines = [s, str(q)]
    for _ in range(q):
        t = draw(st.integers(min_value=1, max_value=2))
        if t == 1:
            lines.append("1")
        else:
            f = draw(st.integers(min_value=1, max_value=2))
            c = draw(st.sampled_from(alpha))
            lines.append("2 %d %s" % (f, c))
    return "\n".join(lines) + "\n"


def inputs():
    return _gen()
