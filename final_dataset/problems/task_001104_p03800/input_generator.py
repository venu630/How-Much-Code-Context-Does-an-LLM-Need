from hypothesis import strategies as st


def _from_assignment(t):
    n = len(t)
    res = []
    for i in range(n):
        same = t[i - 1] == t[(i + 1) % n]
        if t[i] == 'S':
            res.append('o' if same else 'x')
        else:
            res.append('x' if same else 'o')
    return ''.join(res)


EXAMPLES = [
    "6\nooxoox\n",
    "3\noox\n",
    "10\noxooxoxoox\n",
    "3\nooo\n",
    "3\nxxx\n",
    "4\nxxxx\n",
    "5\nooooo\n",
    "200\n" + "o" * 200 + "\n",
    "200\n" + _from_assignment("SW" * 50 + "SSW" * 33 + "W") + "\n",
    "7\nxoxoxox\n",
]


@st.composite
def _gen(draw):
    n = draw(st.one_of(st.integers(3, 8), st.integers(3, 200)))
    mode = draw(st.integers(0, 2))
    if mode == 0:
        s = ''.join(draw(st.lists(st.sampled_from('ox'), min_size=n, max_size=n)))
    elif mode == 1:
        t = ''.join(draw(st.lists(st.sampled_from('SW'), min_size=n, max_size=n)))
        s = _from_assignment(t)
    else:
        c = draw(st.sampled_from('ox'))
        s = c * n
    return f"{n}\n{s}\n"


def inputs():
    return _gen()
