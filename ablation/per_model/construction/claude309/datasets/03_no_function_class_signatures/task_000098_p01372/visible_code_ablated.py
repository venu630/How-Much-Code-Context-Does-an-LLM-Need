from sys import setrecursionlimit
setrecursionlimit(10 ** 8)


    return set(ope(l, r) for l in left for r in right)


    res = set()
    for l in left:
        for r in right:
            if r == 0:
                continue
            if l == 0:
                res.add(0)
                continue
            res.add(abs(l) // abs(r) * ((l * r) // abs(l * r)))
    return res


O = {'+': lambda l, r: set_calc(l, r, lambda l, r: l + r),
     '-': lambda l, r: set_calc(l, r, lambda l, r: l - r),
     '*': lambda l, r: set_calc(l, r, lambda l, r: l * r),
     '/': lambda l, r: div(l, r)}


        self.S = S
        self.pos = i


    return S.S[S.pos] if S.pos < len(S.S) else 'a'


    S.pos += 1


    return set(Source(l.S[:i] + m + r.S[j:]) for l in left for r in right)

memo = dict()

    if S.S in memo:
        return memo[S.S]
    # print(S.S)
    i = S.pos
    left = factor(S)
    res = set()

    if not peek(S) in O:
        return left

    [MASK]

    # print('res:', res, S.S)
    memo[S.S] = res
    return res


    if peek(S) == '(':
        cnt = 1
        next(S)
        res = expr(Source(S.S[S.pos:]))
        while cnt > 0:
            if peek(S) == '(':
                cnt += 1
            elif peek(S) == ')':
                cnt -= 1
            next(S)
    else:
        res = num(S)
    return res


    sign = 1
    if peek(S) == '-':
        sign = -1
        next(S)
    res = 0
    while '0' <= peek(S) <= '9':
        res = res * 10 + int(peek(S))
        next(S)

    return {sign * res}


while True:
    S = input()
    if S == '#':
        break
    memo = dict()
    print(len(expr(Source(S))))