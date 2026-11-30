from sys import setrecursionlimit
setrecursionlimit(10 ** 8)

# ... 




def div(left, right):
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

# ... 







def expr(S):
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

# ... 


 

def num(S):

    # ... 

    return {sign * res}
 


while True:

    # ... 