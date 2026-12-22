import hypothesis.strategies as st

EXAMPLES = [
    "1.0\n2.0\n3.0\n",
    "1.0\n",
    "10.0\n",
    "5.5\n",
    "1.0\n10.0\n1.0\n10.0\n",
    "".join("{:.1f}\n".format(1.0 + 0.2 * (i % 46)) for i in range(50)),
    "7\n3.14159\n9.999999\n",
    "1.000001\n4.25\n8.75\n",
]


@st.composite
def _value(draw):
    kind = draw(st.integers(min_value=0, max_value=3))
    if kind == 0:
        # Endpoint of the allowed range.
        return draw(st.sampled_from(["1.0", "10.0"]))
    if kind == 1:
        # Integer value, either printed as "N.0" or as plain "N".
        k = draw(st.integers(min_value=1, max_value=10))
        return draw(st.sampled_from(["{}.0".format(k), str(k)]))
    if kind == 2:
        # Value with one decimal place.
        t = draw(st.integers(min_value=10, max_value=100))
        return "{:.1f}".format(t / 10)
    # General value with 1 to 6 decimal places.
    x = draw(st.floats(min_value=1.0, max_value=10.0,
                       allow_nan=False, allow_infinity=False))
    d = draw(st.integers(min_value=1, max_value=6))
    s = "{:.{}f}".format(x, d)
    # Rounding must not push the value outside [1.0, 10.0].
    if float(s) > 10.0:
        s = "10.0"
    if float(s) < 1.0:
        s = "1.0"
    return s


@st.composite
def _inputs(draw):
    vals = draw(st.lists(_value(), min_size=1, max_size=50))
    return "\n".join(vals) + "\n"


def inputs():
    return _inputs()
