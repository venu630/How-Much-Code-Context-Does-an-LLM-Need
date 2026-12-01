import math
import string
import itertools
from hypothesis import strategies as st

EXAMPLES = [
    "3 3\n.#.\n..#\n#..\n",
    "2 4\n....\n....\n",
    "4 3\n###\n###\n...\n###\n",
    "1 1\n#\n",
    "1 1\n.\n",
    "1 5\n#.#.#\n",
    "5 1\n#\n.\n#\n.\n#\n",
    "2 2\n#.\n.#\n",
    "40 50\n" + "".join(
        "".join("#" if (i + j) % 2 == 0 else "." for j in range(50)) + "\n"
        for i in range(40)
    ),
    "60 60\n" + "".join(
        "".join("#" if ((i * 7 + j * 13 + i * j) % 5) < 2 else "." for j in range(60)) + "\n"
        for i in range(60)
    ),
]


@st.composite
def _grid(draw):
    h = draw(st.integers(min_value=1, max_value=60))
    maxw = max(1, min(150, 4000 // h))
    w = draw(st.integers(min_value=1, max_value=maxw))
    mode = draw(st.sampled_from(["random", "checker", "uniform", "rows", "cols", "noisy_checker"]))
    rows = []
    if mode == "random":
        p = draw(st.sampled_from([0.2, 0.5, 0.8]))
        bits = draw(st.lists(st.booleans(), min_size=h * w, max_size=h * w))
        for i in range(h):
            rows.append("".join("#" if bits[i * w + j] else "." for j in range(w)))
    elif mode == "checker":
        off = draw(st.integers(0, 1))
        for i in range(h):
            rows.append("".join("#" if (i + j + off) % 2 == 0 else "." for j in range(w)))
    elif mode == "uniform":
        c = draw(st.sampled_from("#."))
        for i in range(h):
            rows.append(c * w)
    elif mode == "rows":
        pat = draw(st.lists(st.sampled_from("#."), min_size=h, max_size=h))
        for i in range(h):
            rows.append(pat[i] * w)
    elif mode == "cols":
        pat = "".join(draw(st.lists(st.sampled_from("#."), min_size=w, max_size=w)))
        for i in range(h):
            rows.append(pat)
    else:
        off = draw(st.integers(0, 1))
        flips = draw(st.lists(st.integers(0, h * w - 1), max_size=min(30, h * w)))
        fs = set(flips)
        for i in range(h):
            r = []
            for j in range(w):
                b = (i + j + off) % 2 == 0
                if i * w + j in fs:
                    b = not b
                r.append("#" if b else ".")
            rows.append("".join(r))
    return "%d %d\n" % (h, w) + "".join(r + "\n" for r in rows)


def inputs():
    return _grid()
