setrecursionlimit(10**8)
    return set(ope(l,r)for l in left for r in right)
    res=set()
    for l in left:
        for r in right:
                continue
                res.add(0)
                continue
            res.add(abs(l)//abs(r)* ((l*r)//abs(l*r)))
    return res
O = {'+': lambda l, r: set_calc(l, r, lambda l, r: l + r),
     '-': lambda l, r: set_calc(l, r, lambda l, r: l - r),
     '*': lambda l, r: set_calc(l, r, lambda l, r: l * r),
     '/': lambda l, r: div(l, r)}
        self.S=S
        self.pos=i
    return S.S[S.pos]if S.pos<len(S.S)else'a'
    S.pos+=1
    return set(Source(l.S[:i]+m+r.S[j:])for l in left for r in right)
memo = dict()
        return memo[S.S]
    i=S.pos
    left=factor(S)
    res=set()
        return left
    [MASK]
    memo[S.S]=res
    return res
        cnt=1
        next(S)
        res=expr(Source(S.S[S.pos:]))
        while cnt > 0:
                cnt+=1
                cnt-=1
            next(S)
        res=num(S)
    return res
    sign=1
        sign=-1
        next(S)
    res=0
    while '0' <= peek(S) <= '9':
        res=res*10+int(peek(S))
        next(S)
    return {sign*res}
while True:
    S=input()
        break
    memo=dict()
    print(len(expr(Source(S))))