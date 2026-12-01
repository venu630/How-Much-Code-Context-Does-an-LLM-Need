import string
from hypothesis import strategies as st

EXAMPLES = [
    "aabc\n3\n1\n2\n1\nvwxyz\n2\n3\n4\n-\n",
    "ab\n1\n1\n-\n",
    "aa\n3\n1\n1\n1\n-\n",
    "ABCdef\n2\n5\n1\n-\n",
    ("a" * 100 + "Z" * 100) + "\n100\n" + "".join(f"{(i % 199) + 1}\n" for i in range(100)) + "-\n",
    "".join("xyz\n2\n1\n2\n" for _ in range(10)) + "-\n",
    "abcdeefab\n1\n4\n-\n",
]


@st.composite
def _dataset(draw):
    n = draw(st.one_of(st.integers(2, 5), st.integers(2, 200)))
    s = draw(st.text(alphabet=string.ascii_letters, min_size=n, max_size=n))
    m = draw(st.one_of(st.integers(1, 5), st.integers(1, 100)))
    hs = draw(st.lists(st.integers(1, n - 1), min_size=m, max_size=m))
    return s + "\n" + str(m) + "\n" + "".join(f"{h}\n" for h in hs)


@st.composite
def _input(draw):
    k = draw(st.integers(1, 10))
    ds = [draw(_dataset()) for _ in range(k)]
    return "".join(ds) + "-\n"


def inputs():
    return _input()
