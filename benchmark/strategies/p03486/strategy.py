# MASK_UNREACHABLE
from hypothesis import strategies as st
import string

EXAMPLES = [
    "yx\naxy\n",
    "ratcode\natlas\n",
    "cd\nabc\n",
    "w\nww\n",
    "zzz\nzzz\n",
    "a\na\n",
    "a\nz\n",
    "z\na\n",
    "a" * 100 + "\n" + "a" * 100 + "\n",
    "z" * 100 + "\n" + "a" * 99 + "b\n",
]


def inputs():
    @st.composite
    def gen(draw):
        alpha = draw(st.sampled_from(["ab", "abc", "xyz", string.ascii_lowercase, "z", "a"]))
        letters = st.sampled_from(list(alpha))
        s = "".join(draw(st.lists(letters, min_size=1, max_size=100)))
        mode = draw(st.integers(0, 3))
        if mode == 0:
            t = s
        elif mode == 1:
            t = s + "".join(draw(st.lists(letters, min_size=0, max_size=100 - len(s))))
            if not t:
                t = s
        else:
            t = "".join(draw(st.lists(letters, min_size=1, max_size=100)))
        return s + "\n" + t + "\n"

    return gen()
