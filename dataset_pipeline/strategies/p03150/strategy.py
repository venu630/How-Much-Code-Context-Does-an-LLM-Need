# MASK_UNREACHABLE
import string
import hypothesis.strategies as st

KEY = "keyence"

EXAMPLES = [
    "keyofscience\n",
    "mpyszsbznf\n",
    "ashlfyha\n",
    "keyence\n",
    "keyencez\n",
    "zkeyence\n",
    "kkeyence\n",
    "keyencekeyence\n",
    "k" + "a" * 93 + "eyence\n",
    "abcdefg\n",
]

letters = st.sampled_from(string.ascii_lowercase)
biased_letters = st.sampled_from("keyncabz")


@st.composite
def _keyence_like(draw):
    k = draw(st.integers(min_value=0, max_value=7))
    mid_len = draw(st.integers(min_value=0, max_value=93))
    alpha = draw(st.sampled_from([letters, biased_letters]))
    mid = "".join(draw(st.lists(alpha, min_size=mid_len, max_size=mid_len)))
    return KEY[:k] + mid + KEY[k:]


@st.composite
def _near_miss(draw):
    base = list(draw(_keyence_like()))
    idx = draw(st.integers(min_value=0, max_value=len(base) - 1))
    base[idx] = draw(letters)
    return "".join(base)


@st.composite
def _random_str(draw):
    n = draw(st.integers(min_value=7, max_value=100))
    alpha = draw(st.sampled_from([letters, biased_letters]))
    return "".join(draw(st.lists(alpha, min_size=n, max_size=n)))


@st.composite
def _two_inserts(draw):
    a = draw(st.integers(min_value=0, max_value=7))
    b = draw(st.integers(min_value=a, max_value=7))
    m1 = "".join(draw(st.lists(letters, min_size=1, max_size=40)))
    m2 = "".join(draw(st.lists(letters, min_size=1, max_size=40)))
    return KEY[:a] + m1 + KEY[a:b] + m2 + KEY[b:]


def inputs():
    return st.one_of(
        _keyence_like(), _near_miss(), _random_str(), _two_inserts()
    ).map(lambda s: s + "\n")
