import hypothesis.strategies as st

def _fmt(vals):
    return "\n".join(str(v) for v in vals) + "\n0\n"

EXAMPLES = [
    "500\n2200\n0\n",
    "500\n0\n",
    "5000\n0\n",
    "600\n700\n800\n900\n1000\n0\n",
    "5000\n4900\n4800\n500\n0\n",
    "1200\n1500\n2000\n2400\n3000\n3600\n0\n",
    _fmt([100 * k for k in range(5, 51)]),
    _fmt([5000] * 50),
]

def inputs():
    val = st.one_of(
        st.integers(min_value=5, max_value=50).map(lambda k: 100 * k),
        st.sampled_from([500, 600, 5000, 4900, 1000, 1500, 2000]),
    )
    return st.lists(val, min_size=1, max_size=50).map(_fmt)
