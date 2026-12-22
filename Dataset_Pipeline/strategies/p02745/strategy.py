import hypothesis.strategies as st

EXAMPLES = [
    "a?c\nder\ncod\n",
    "atcoder\natcoder\n???????\n",
    "a\nb\nc\n",
    "?\n?\n?\n",
    "a\na\na\n",
    "ab\nba\nab\n",
    "abcabc\nbca\ncab\n",
    "a" * 200 + "\n" + "b" * 200 + "\n" + "?" * 200 + "\n",
    "ab?" * 60 + "\n" + "?ba" * 60 + "\n" + "abab" * 50 + "\n",
    "zzzz\naz?z\n??a?\n",
]


@st.composite
def _from_base(draw):
    alpha = draw(st.sampled_from(["ab", "abc", "a", "abcdefghijklmnopqrstuvwxyz"]))
    n = draw(st.integers(min_value=1, max_value=200))
    s = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
    qp = draw(st.sampled_from([0.0, 0.1, 0.3, 0.7, 1.0]))
    res = []
    for _ in range(3):
        i = draw(st.integers(min_value=0, max_value=n - 1))
        j = draw(st.integers(min_value=i + 1, max_value=n))
        sub = list(s[i:j])
        if qp > 0:
            mask = draw(st.lists(st.booleans(), min_size=len(sub), max_size=len(sub)))
            bias = draw(st.integers(min_value=0, max_value=10))
            for k in range(len(sub)):
                if mask[k] and (bias < qp * 10 or qp == 1.0):
                    sub[k] = "?"
        res.append("".join(sub))
    return "\n".join(res) + "\n"


@st.composite
def _random(draw):
    alpha = draw(st.sampled_from(["a?", "ab?", "abc?", "ab", "abcdefghijklmnopqrstuvwxyz?"]))
    res = []
    for _ in range(3):
        n = draw(st.integers(min_value=1, max_value=draw(st.sampled_from([3, 10, 50, 200]))))
        res.append(draw(st.text(alphabet=alpha, min_size=n, max_size=n)))
    return "\n".join(res) + "\n"


def inputs():
    return st.one_of(_from_base(), _random())
