import string
from hypothesis import strategies as st


def _build(n, s, ops):
    return f"{n} {len(ops)}\n{s}\n" + "".join(o + "\n" for o in ops)


def _walk(n, choices):
    # Turn a list of integer choices into queries that keep 1 <= l <= r <= n.
    l, r = 1, 1
    ops = []
    for c in choices:
        valid = []
        if l + 1 <= r:
            valid.append("L++")
        if l > 1:
            valid.append("L--")
        if r < n:
            valid.append("R++")
        if r - 1 >= l:
            valid.append("R--")
        op = valid[c % len(valid)]
        if op == "L++":
            l += 1
        elif op == "L--":
            l -= 1
        elif op == "R++":
            r += 1
        else:
            r -= 1
        ops.append(op)
    return ops


EXAMPLES = [
    "5 4\nabcde\nR++\nR++\nL++\nL--\n",
    "4 6\nabab\nR++\nL++\nR++\nL++\nR++\nL++\n",
    "10 13\naacacbabac\nR++\nR++\nL++\nR++\nR++\nL++\nL++\nR++\nR++\nL--\nL--\nR--\nR--\n",
    "2 1\naz\nR++\n",
    "2 2\naa\nR++\nL++\n",
    _build(200, "a" * 200, ["R++"] * 199 + ["L++"] * 199),
    _build(200, ("ab" * 100), _walk(200, [i * 7 + 3 for i in range(200)])),
    _build(50, "abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcab",
           _walk(50, [(i * i) % 11 for i in range(200)])),
]


@st.composite
def _gen(draw):
    n = draw(st.integers(min_value=2, max_value=200))
    k = draw(st.sampled_from([1, 2, 3, 26]))
    alpha = string.ascii_lowercase[:k]
    s = draw(st.text(alphabet=alpha, min_size=n, max_size=n))
    m = draw(st.integers(min_value=1, max_value=200))
    mode = draw(st.integers(min_value=0, max_value=2))
    if mode == 0:
        choices = draw(st.lists(st.integers(min_value=0, max_value=11),
                                min_size=m, max_size=m))
    elif mode == 1:
        # Biased toward growing right then moving.
        choices = draw(st.lists(st.sampled_from([0, 0, 1, 2]),
                                min_size=m, max_size=m))
    else:
        choices = draw(st.lists(st.sampled_from([1, 2, 3]),
                                min_size=m, max_size=m))
    ops = _walk(n, choices)
    return _build(n, s, ops)


def inputs():
    return _gen()
