# MASK_UNREACHABLE
import string
from hypothesis import strategies as st

EXAMPLES = [
    "7\nnikoandsolstice\n",
    "40\nferelibenterhominesidquodvoluntcredunt\n",
    "1\na\n",
    "1\nab\n",
    "100\n" + "z" * 100 + "\n",
    "99\n" + "a" * 100 + "\n",
    "100\nq\n",
    "5\nabcde\n",
    "4\nabcde\n",
]

@st.composite
def _gen(draw):
    n = draw(st.integers(1, 100))
    mode = draw(st.integers(0, 3))
    if mode == 0:
        k = n
    elif mode == 1:
        k = max(1, n - 1)
    else:
        k = draw(st.integers(1, 100))
    alpha = draw(st.sampled_from([string.ascii_lowercase, "ab", "z"]))
    s = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
    return f"{k}\n{s}\n"

def inputs():
    return _gen()
