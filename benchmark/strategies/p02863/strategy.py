# MASK_UNREACHABLE
from hypothesis import strategies as st

def _fmt(t, items):
    lines = ["%d %d" % (len(items), t)]
    for a, b in items:
        lines.append("%d %d" % (a, b))
    return "\n".join(lines) + "\n"

EXAMPLES = [
    "2 60\n10 10\n100 100\n",
    "3 60\n10 10\n10 20\n10 30\n",
    "3 60\n30 10\n30 20\n30 30\n",
    "10 100\n15 23\n20 18\n13 17\n24 12\n18 29\n19 27\n23 21\n18 20\n27 15\n22 25\n",
    "2 1\n1 1\n1 1\n",
    "2 1\n3000 3000\n3000 3000\n",
    "2 3000\n3000 1\n1 3000\n",
    _fmt(3000, [(3000, 3000)] * 20),
    _fmt(1, [(1, i + 1) for i in range(30)]),
]

@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=40))
    t = draw(st.one_of(st.integers(1, 3000), st.integers(1, 50), st.sampled_from([1, 2, 3000])))
    budget = 1500000
    max_a = max(1, min(3000, (budget // n - t) // n))
    a_strat = st.one_of(st.integers(1, max_a), st.integers(1, min(max_a, 50)))
    b_strat = st.one_of(st.integers(1, 3000), st.integers(1, 20), st.sampled_from([1, 3000]))
    items = draw(st.lists(st.tuples(a_strat, b_strat), min_size=n, max_size=n))
    return _fmt(t, items)

def inputs():
    return _gen()
