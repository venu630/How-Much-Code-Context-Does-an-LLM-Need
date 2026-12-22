from sys import setrecursionlimit
setrecursionlimit(10 ** 8)


              


    res = set()
    for l in left:
        for r in right:
            if r == 0:
                
            if l == 0:
                res.add(0)
                
            res.add(abs(l) // abs(r) * ((l * r) // abs(l * r)))
     


O = {'+': lambda l, r: set_calc(l, r, lambda l, r: l + r),
     '-': lambda l, r: set_calc(l, r, lambda l, r: l - r),
     '*': lambda l, r: set_calc(l, r, lambda l, r: l * r),
     '/': lambda l, r: div(l, r)}


        self.S = S
        self.pos = i


           


    S.pos += 1


                 

memo = dict()

    if S.S in memo:
         
    i = S.pos
    left = factor(S)
    res = set()

    if not peek(S) in O:
         

    [MASK]

    memo[S.S] = res
     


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
     


    sign = 1
    if peek(S) == '-':
        sign = -1
        next(S)
    res = 0
    while '0' <= peek(S) <= '9':
        res = res * 10 + int(peek(S))
        next(S)

       


while True:
    S = input()
    if S == '#':
        
    memo = dict()
    print(len(expr(Source(S))))