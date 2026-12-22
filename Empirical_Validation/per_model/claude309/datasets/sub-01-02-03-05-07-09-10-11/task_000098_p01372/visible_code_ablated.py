setrecursionlimit(10**8)
            
    res=set()
            if r == 0:
                
            if l == 0:
                res.add(0)
                
            res.add(abs(l)//abs(r)* ((l*r)//abs(l*r)))
     
        self.S=S
        self.pos=i
      
    S.pos+=1
            
    if S.S in memo:
         
    i=S.pos
    left=factor(S)
    res=set()
    if not peek(S) in O:
         
    [MASK]
    memo[S.S]=res
     
    if peek(S) == '(':
        cnt=1
        next(S)
        res=expr(Source(S.S[S.pos:]))
            if peek(S) == '(':
                cnt+=1
            elif peek(S) == ')':
                cnt-=1
            next(S)
    else:
        res=num(S)
     
    sign=1
    if peek(S) == '-':
        sign=-1
        next(S)
    res=0
        res=res*10+int(peek(S))
        next(S)
     
    S=input()
    if S == '#':
        
    memo=dict()
    print(len(expr(Source(S))))