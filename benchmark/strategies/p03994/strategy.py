import string
from hypothesis import strategies as st

EXAMPLES = [
    "xyz\n4\n",
    "a\n25\n",
    "codefestival\n100\n",
    "z\n1\n",
    "a\n1000000000\n",
    "zzzzzzzzzz\n5\n",
    "abcdefghijklmnopqrstuvwxyz\n1000000000\n",
    "aaaab\n1\n",
    "bcd\n24\n",
    "y" * 200 + "\n" + "300\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 4))
    n = draw(st.integers(1, 200))
    if mode == 0:
        alpha = string.ascii_lowercase
    elif mode == 1:
        alpha = "uvwxyz"
    elif mode == 2:
        alpha = "abyz"
    else:
        alpha = draw(st.text(alphabet=string.ascii_lowercase, min_size=1, max_size=5))
    s = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
    kmode = draw(st.integers(0, 3))
    if kmode == 0:
        k = draw(st.integers(1, 30))
    elif kmode == 1:
        need = sum((26 - (ord(c) - 97)) % 26 for c in s[:-1])
        k = max(1, need + draw(st.integers(-20, 20)))
    elif kmode == 2:
        k = draw(st.integers(1, 10**9))
    else:
        k = draw(st.sampled_from([1, 25, 26, 27, 10**9, 10**9 - 1]))
    return s + "\n" + str(k) + "\n"


def inputs():
    return _gen()
