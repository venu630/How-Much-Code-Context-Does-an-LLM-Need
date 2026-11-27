# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "3200\npink\n",
    "3199\npink\n",
    "4049\nred\n",
    "2800\na\n",
    "4999\nabcdefghij\n",
    "3200\nz\n",
    "3199\naaaaaaaaaa\n",
    "4500\naabbaab\n",
]


def inputs():
    @st.composite
    def gen(draw):
        a = draw(st.one_of(
            st.integers(min_value=2800, max_value=4999),
            st.sampled_from([2800, 3199, 3200, 3201, 4999]),
        ))
        s = draw(st.text(alphabet=string.ascii_lowercase, min_size=1, max_size=10))
        return f"{a}\n{s}\n"
    return gen()
