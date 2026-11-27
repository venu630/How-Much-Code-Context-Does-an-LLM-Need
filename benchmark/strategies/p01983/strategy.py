import hypothesis.strategies as st

EXAMPLES = [
    "[+c[+a[^bd]]]\n0404\n[*b[*[*cd]a]]\n7777\n[^[^ab][^cd]]\n1295\na\n9876\n[^dd]\n9090\n.\n",
    "a\n0000\n.\n",
    "d\n9999\n.\n",
    "[+[+[+[+[+[+[+[+[+[+[+[+[+[+[+[+[+[+[+abcdabcdabcdabcdabcd]]]]]]]]]]]]]]]]]]]\n1234\n.\n",
    "[^[^[^[^[^[^[^[^[^[^[^[^[^[^[^[^[^[^[^abcdabcdabcdabcdabcd]]]]]]]]]]]]]]]]]]]\n0000\n.\n",
    "[*[*ab][*cd]]\n8888\n[^aa]\n5555\n.\n",
    "[+[*ab][^cd]]\n0919\n[*[+ab][+cd]]\n0000\n.\n",
]


@st.composite
def _tree(draw, leaves):
    if leaves == 1:
        return draw(st.sampled_from("abcd"))
    left = draw(st.integers(1, leaves - 1))
    op = draw(st.sampled_from("+*^"))
    l = draw(_tree(left))
    r = draw(_tree(leaves - left))
    return "[" + op + l + r + "]"


@st.composite
def _dataset(draw):
    leaves = draw(st.one_of(st.integers(1, 4), st.integers(1, 20), st.just(20)))
    s = draw(_tree(leaves))
    p = "".join(draw(st.lists(st.sampled_from("0123456789"), min_size=4, max_size=4)))
    return s + "\n" + p + "\n"


@st.composite
def _input(draw):
    k = draw(st.integers(1, 4))
    parts = [draw(_dataset()) for _ in range(k)]
    return "".join(parts) + ".\n"


def inputs():
    return _input()
