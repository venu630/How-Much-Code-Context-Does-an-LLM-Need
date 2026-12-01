from hypothesis import strategies as st

EXAMPLES = [
    "125\n",
    "9999999999\n",
    "1\n",
    "9\n",
    "11\n",
    "1111111111\n",
    "123456789\n",
    "987654321\n",
    "5\n",
    "19\n",
]

def inputs():
    digits = st.sampled_from("123456789")
    return st.lists(digits, min_size=1, max_size=10).map(lambda l: "".join(l) + "\n")
