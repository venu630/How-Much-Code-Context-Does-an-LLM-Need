from hypothesis import strategies as st

EXAMPLES = [
    "issii\n2\n",
    "qq\n81\n",
    "cooooooooonteeeeeeeeeest\n999993333\n",
    "a\n1\n",
    "a\n1000000000\n",
    "a" * 100 + "\n" + "1000000000\n",
    "ab" * 50 + "\n" + "7\n",
    "aaabaaa\n3\n",
    "abcdefghijklmnopqrstuvwxyz\n1\n",
    "zzzzzyzzzz\n999999999\n",
]


@st.composite
def _gen(draw):
    mode = draw(st.integers(0, 3))
    if mode == 0:
        alpha = draw(st.sampled_from(["a", "ab", "abc", "xyz"]))
        s = draw(st.text(alphabet=alpha, min_size=1, max_size=100))
    elif mode == 1:
        # runs of characters
        runs = draw(st.lists(
            st.tuples(st.sampled_from("abcdefghijklmnopqrstuvwxyz"), st.integers(1, 15)),
            min_size=1, max_size=20))
        s = "".join(c * n for c, n in runs)[:100]
        # same first and last char sometimes
        if draw(st.booleans()) and len(s) >= 2:
            s = s[:-1] + s[0]
    elif mode == 2:
        s = draw(st.text(alphabet="abcdefghijklmnopqrstuvwxyz", min_size=1, max_size=100))
    else:
        c = draw(st.sampled_from("abcdefghijklmnopqrstuvwxyz"))
        s = c * draw(st.integers(1, 100))
    if not s:
        s = "a"
    k = draw(st.one_of(st.integers(1, 10), st.integers(1, 10**9),
                       st.sampled_from([1, 2, 10**9, 10**9 - 1])))
    return s + "\n" + str(k) + "\n"


def inputs():
    return _gen()
