import hypothesis.strategies as st


@st.composite
def _balanced(draw):
    # Letter counts that are close to each other: these are the YES-leaning cases.
    n = draw(st.integers(min_value=0, max_value=66))
    da = draw(st.integers(min_value=-1, max_value=1))
    db = draw(st.integers(min_value=-1, max_value=1))
    dc = draw(st.integers(min_value=-1, max_value=1))
    counts = [max(0, n + da), max(0, n + db), max(0, n + dc)]
    if sum(counts) == 0:
        counts[0] = 1
    letters = ["a"] * counts[0] + ["b"] * counts[1] + ["c"] * counts[2]
    perm = draw(st.permutations(letters))
    return "".join(perm) + "\n"


@st.composite
def _random_str(draw):
    # Arbitrary strings over the alphabet, short or medium length.
    s = draw(
        st.lists(
            st.sampled_from("abc"),
            min_size=1,
            max_size=draw(st.sampled_from([5, 12, 40, 200])),
        )
    )
    return "".join(s) + "\n"


@st.composite
def _skewed(draw):
    # Counts chosen independently, often quite unbalanced.
    a = draw(st.integers(min_value=0, max_value=70))
    b = draw(st.integers(min_value=0, max_value=70))
    c = draw(st.integers(min_value=0, max_value=60))
    if a + b + c == 0:
        a = 1
    letters = ["a"] * a + ["b"] * b + ["c"] * c
    perm = draw(st.permutations(letters))
    return "".join(perm) + "\n"


def inputs():
    return st.one_of(_balanced(), _balanced(), _random_str(), _skewed())


EXAMPLES = [
    "abac\n",
    "aba\n",
    "babacccabab\n",
    "a\n",
    "ab\n",
    "aaa\n",
    "abc\n",
    "aabbcc\n",
    "abc" * 66 + "ab\n",
    "a" * 70 + "b" * 69 + "c" * 50 + "\n",
]
