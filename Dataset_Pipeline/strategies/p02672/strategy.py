import string
from hypothesis import strategies as st

ALPHA = string.ascii_lowercase + string.ascii_uppercase + "1234567890"


def _ed(a, b):
    m = len(a)
    if m == 0:
        return len(b)
    if len(b) == 0:
        return m
    mask = (1 << m) - 1
    high = 1 << (m - 1)
    peq = {}
    for i, c in enumerate(a):
        peq[c] = peq.get(c, 0) | (1 << i)
    pv = mask
    mv = 0
    score = m
    for c in b:
        eq = peq.get(c, 0)
        xv = eq | mv
        xh = (((((eq & pv) + pv) & mask) ^ pv) | eq)
        ph = mv | (~(xh | pv) & mask)
        mh = pv & xh
        if ph & high:
            score += 1
        elif mh & high:
            score -= 1
        ph = ((ph << 1) | 1) & mask
        mh = (mh << 1) & mask
        pv = mh | (~(xv | ph) & mask)
        mv = ph & xv
    return score


def _simulate(S):
    out = []

    def ask(t):
        d = _ed(t, S)
        out.append(d)
        return d

    state = {"lenstr": 128}

    def placer(lettre, n, poss):
        if n == 0:
            return [], 0
        if n == len(poss):
            return poss, 0
        half = poss[:len(poss) // 2]
        hs = set(half)
        L = state["lenstr"]
        totry = "".join([lettre if i in hs else "#" for i in range(L)])
        testres = L - ask(totry)
        a = placer(lettre, testres, half)
        b = placer(lettre, n - testres, poss[len(poss) // 2:])
        return (a[0] + b[0], a[1] + b[1] + 1)

    lestrdef = False
    dp = {}
    tr = 0
    for i in ALPHA:
        L = state["lenstr"]
        nbi = L - ask(i * L)
        if nbi and not lestrdef:
            state["lenstr"] = ask(i * nbi) + nbi
            lestrdef = True
        tr += 1
        if nbi:
            dp[i] = nbi
        if sum(dp.values()) == state["lenstr"]:
            break
        if tr == len(ALPHA) - 1:
            dp[ALPHA[-1]] = state["lenstr"] - sum(dp.values())
            break
    L = state["lenstr"]
    ss = [None] * L
    poss = list(range(L))
    keysleft = len(dp)
    keyss = sorted(dp.keys(), key=lambda x: -dp[x])
    for ii in range(len(keyss)):
        i = keyss[ii]
        if keysleft != 2 or dp[keyss[ii]] + dp[keyss[ii + 1]] != 2:
            p = placer(i, dp[i], poss)
            for k in p[0]:
                ss[k] = i
                poss = [j for j in poss if j != k]
        else:
            ss1 = ss[:]
            ss2 = ss[:]
            p1, p2 = [k for k in range(L) if ss[k] is None]
            ss1[p1] = i
            ss2[p2] = i
            ss1[p2] = keyss[ii + 1]
            ss2[p1] = keyss[ii + 1]
            if ask("".join(ss1)):
                ask("".join(ss2))
            break
        keysleft -= 1
    return "\n".join(str(x) for x in out) + "\n"


EXAMPLES = [
    _simulate("Atcod3rIsGreat"),
    _simulate("a"),
    _simulate("ab"),
    _simulate("aabc"),
    _simulate("z" * 128),
    _simulate("09"),
    _simulate("Z9x0"),
    _simulate((ALPHA * 3)[:128]),
    _simulate("0" * 128),
    _simulate("abababababcccdddd0"),
]


@st.composite
def _password(draw):
    mode = draw(st.integers(0, 4))
    if mode == 0:
        n = draw(st.integers(1, 10))
        chars = st.sampled_from(ALPHA)
    elif mode == 1:
        n = draw(st.integers(1, 128))
        chars = st.sampled_from(ALPHA)
    elif mode == 2:
        k = draw(st.integers(1, 5))
        sub = draw(st.lists(st.sampled_from(ALPHA), min_size=k, max_size=k, unique=True))
        n = draw(st.integers(1, 60))
        chars = st.sampled_from(sub)
    elif mode == 3:
        n = draw(st.integers(1, 30))
        chars = st.sampled_from("890Zy")
    else:
        n = draw(st.integers(2, 40))
        chars = st.sampled_from(ALPHA)
    s = draw(st.lists(chars, min_size=n, max_size=n))
    s = "".join(s)
    if set(s) == {"0"} and len(s) != 128:
        s = s[:-1] + "a" if len(s) > 1 else "a"
    return s


@st.composite
def _inp(draw):
    s = draw(_password())
    return _simulate(s)


def inputs():
    return _inp()
