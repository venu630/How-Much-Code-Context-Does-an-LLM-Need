from sys import setrecursionlimit
setrecursionlimit(  )


    return set(ope(l, r) for l in left for r in right)


      
    for l in left:
        for r in right:
            if r == 0:
                continue
            if l == 0:
                res.add(0)
                continue
            res.add(          )
    return res


O = {'+': lambda l, r: set_calc(l, r, lambda l, r: l + r),
     '-': lambda l, r: set_calc(l, r, lambda l, r: l - r),
     '*': lambda l, r: set_calc(l, r, lambda l, r: l * r),
     '/': lambda l, r: div(l, r)}


          
          


    return S.S[S.pos] if S.pos < len(S.S) else 'a'


      


    return set(Source(l.S[:i] + m + r.S[j:]) for l in left for r in right)

memo = dict()

    if S.S in memo:
        return memo[S.S]
      
      
      

    if not peek(S) in O:
        return left

    [MASK]

      
    return res


    if peek(S) == '(':
          
        next(S)
          
        while cnt > 0:
            if peek(S) == '(':
                  
            elif peek(S) == ')':
                  
            next(S)
    else:
          
    return res


      
    if peek(S) == '-':
          
        next(S)
      
    while '0' <= peek(S) <= '9':
              
        next(S)

    return {sign * res}


while True:
      input()
    if S == '#':
        break
      
    print(len(expr(Source(S))))