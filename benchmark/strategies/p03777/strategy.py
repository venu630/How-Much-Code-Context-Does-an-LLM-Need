# MASK_UNREACHABLE
from hypothesis import strategies as st

EXAMPLES = [
    "H H\n",
    "D H\n",
    "D D\n",
    "H D\n",
    "H H\n",
]


def inputs():
    return st.tuples(st.sampled_from(["H", "D"]), st.sampled_from(["H", "D"])).map(
        lambda t: f"{t[0]} {t[1]}\n"
    )
