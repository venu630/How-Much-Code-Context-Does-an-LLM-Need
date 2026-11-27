# MASK_UNREACHABLE
from hypothesis import strategies as st


def _majority(colors, balls):
    r = sum(1 for b in balls if colors[b - 1] == 'R')
    return "Red" if 2 * r > len(balls) else "Blue"


def _simulate(N, colors):
    resp = []
    ans = [""] * (2 * N)
    q = [i + 1 for i in range(N)]
    base = _majority(colors, q)
    resp.append(base)
    l = 1
    r = N + 3
    while r - l > 1:
        now = (l + r) // 2
        rep = [i + now for i in range(N)]
        if max(rep) > 2 * N:
            return None
        res = _majority(colors, rep)
        resp.append(res)
        if base == res:
            l = now
        else:
            r = now
    R = []
    B = []
    if l + N - 1 >= 2 * N:
        return None
    if base == "Red":
        ans[l - 1] = "R"
        ans[l + N - 1] = "B"
        R.append(l - 1)
        B.append(l + N - 1)
    else:
        ans[l - 1] = "B"
        ans[l + N - 1] = "R"
        B.append(l - 1)
        R.append(l + N - 1)
    for i in range(2 * N):
        if l <= i + 1 <= l + N:
            continue
        rep = [k + l for k in range(N - 1)]
        rep.append(i + 1)
        res = _majority(colors, rep)
        resp.append(res)
        if res == "Red":
            ans[i] = "R"
            R.append(i)
        else:
            ans[i] = "B"
            B.append(i)
    if len(R) < N // 2 or len(B) < N // 2:
        return None
    check = []
    for i in range(N // 2):
        check.append(R[i] + 1)
        check.append(B[i] + 1)
    for i in range(2 * N):
        if ans[i] != "":
            continue
        rep = check + [i + 1]
        res = _majority(colors, rep)
        resp.append(res)
        ans[i] = "R" if res == "Red" else "B"
    return resp


def _fix_and_make(N, colors):
    resp = _simulate(N, colors)
    if resp is None:
        for s in range(1, 2 * N):
            c2 = colors[s:] + colors[:s]
            resp = _simulate(N, c2)
            if resp is not None:
                break
    if resp is None:
        resp = _simulate(N, "RB" * N)
    return str(N) + "\n" + "".join(x + "\n" for x in resp)


def _examples():
    return [
        _fix_and_make(3, "RRBBRB"),
        _fix_and_make(1, "RB"),
        _fix_and_make(1, "BR"),
        _fix_and_make(3, "BBBRRR"),
        _fix_and_make(5, "RBRBRBRBRB"),
        _fix_and_make(99, "RB" * 99),
        _fix_and_make(99, "BR" * 99),
        _fix_and_make(97, "B" * 50 + "R" * 97 + "B" * 47),
    ]


EXAMPLES = _examples()


@st.composite
def _gen(draw):
    k = draw(st.one_of(st.integers(0, 4), st.integers(0, 49)))
    N = 2 * k + 1
    mode = draw(st.integers(0, 3))
    if mode == 0 or mode == 3:
        colors = "".join(draw(st.permutations(['R'] * N + ['B'] * N)))
    elif mode == 1:
        shift = draw(st.integers(0, 2 * N - 1))
        first = draw(st.sampled_from(['R', 'B']))
        other = 'B' if first == 'R' else 'R'
        base = first * N + other * N
        colors = base[shift:] + base[:shift]
    else:
        first = draw(st.sampled_from(['R', 'B']))
        other = 'B' if first == 'R' else 'R'
        colors = (first + other) * N
    return _fix_and_make(N, colors)


def inputs():
    return _gen()
