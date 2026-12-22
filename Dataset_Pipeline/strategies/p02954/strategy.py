import hypothesis.strategies as st

EXAMPLES = [
    "RRLRL\n",
    "RRLLLLRLRRLL\n",
    "RRRLLRLLRRRLLLLL\n",
    "RL\n",
    "RLL\n",
    "RRL\n",
    "R" * 100 + "L" * 100 + "\n",
    "RL" * 100 + "\n",
    "R" + "L" * 199 + "\n",
    "R" * 199 + "L" + "\n",
]


@st.composite
def _random_str(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    mid = draw(st.text(alphabet="LR", min_size=n - 2, max_size=n - 2))
    return "R" + mid + "L"


@st.composite
def _runs_str(draw):
    k = draw(st.integers(min_value=1, max_value=8))
    parts = []
    total = 0
    for _ in range(k):
        a = draw(st.integers(min_value=1, max_value=25))
        b = draw(st.integers(min_value=1, max_value=25))
        if total + a + b > 200:
            break
        parts.append("R" * a + "L" * b)
        total += a + b
    if not parts:
        parts = ["RL"]
    return "".join(parts)


@st.composite
def _pattern_str(draw):
    unit = draw(st.text(alphabet="LR", min_size=1, max_size=6))
    reps = draw(st.integers(min_value=1, max_value=30))
    mid = (unit * reps)[:196]
    return "R" + mid + "L"


def inputs():
    return st.one_of(_random_str(), _runs_str(), _pattern_str()).map(lambda s: s + "\n")
