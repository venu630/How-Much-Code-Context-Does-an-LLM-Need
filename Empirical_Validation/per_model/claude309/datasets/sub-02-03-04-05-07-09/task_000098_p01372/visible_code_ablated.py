from sys import setrecursionlimit
setrecursionlimit(10 ** 8)


              


    res = set()
                
                res.add(0)
                
            res.add(abs(l) // abs(r) * ((l * r) // abs(l * r)))
     




        self.S = S
        self.pos = i


           


    S.pos += 1


                 


         
    i = S.pos
    left = factor(S)
    res = set()

         

    [MASK]

    memo[S.S] = res
     


        cnt = 1
        next(S)
        res = expr(Source(S.S[S.pos:]))
                cnt += 1
                cnt -= 1
            next(S)
        res = num(S)
     


    sign = 1
        sign = -1
        next(S)
    res = 0
        res = res * 10 + int(peek(S))
        next(S)

       


    S = input()
        
    memo = dict()
    print(len(expr(Source(S))))