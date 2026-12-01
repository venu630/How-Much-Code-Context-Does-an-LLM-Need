# MASK_UNREACHABLE
import hypothesis.strategies as st

EXAMPLES = [
    "0??\n",
    "0??0\n",
    "??00????0??0????0?0??00??1???11?1?1???1?11?111???1\n",
    "?\n",
    "0\n",
    "1\n",
    "?" * 200 + "\n",
    ("0" * 50 + "?" * 50 + "1" * 50 + "?" * 50) + "\n",
    ("?1" * 100) + "\n",
    ("0?" * 60 + "1??" * 26) + "\n",
]


@st.composite
def _random_string(draw):
    n = draw(st.integers(min_value=1, max_value=200))
    weights = draw(st.sampled_from([
        "01?", "0?", "1?", "?", "01??", "0??", "1??", "01", "0011?"
    ]))
    chars = draw(st.lists(st.sampled_from(list(weights)), min_size=n, max_size=n))
    return "".join(chars)


@st.composite
def _runs_string(draw):
    k = draw(st.integers(min_value=1, max_value=12))
    parts = []
    total = 0
    for _ in range(k):
        c = draw(st.sampled_from(["0", "1", "?", "?"]))
        ln = draw(st.integers(min_value=1, max_value=30))
        if total + ln > 200:
            ln = 200 - total
        if ln <= 0:
            break
        parts.append(c * ln)
        total += ln
    s = "".join(parts)
    if not s:
        s = "?"
    return s


@st.composite
def _small_string(draw):
    n = draw(st.integers(min_value=1, max_value=8))
    chars = draw(st.lists(st.sampled_from(["0", "1", "?"]), min_size=n, max_size=n))
    return "".join(chars)


@st.composite
def _gen(draw):
    s = draw(st.one_of(_random_string(), _runs_string(), _small_string()))
    return s + "\n"


def inputs():
    return _gen()
