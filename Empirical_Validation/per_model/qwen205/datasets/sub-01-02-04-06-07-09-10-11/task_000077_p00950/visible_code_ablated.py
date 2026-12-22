
for c in s:
        
        mapping[c]=cnt
        cnt+=1
    v=mapping[c]
    counter[v]=counter.get(v,0)+1
    
    exit(0)
def solve(read):
    cur=failed=0
    def next():
        nonlocal cur
        cur+=1
    def error():
        nonlocal failed
        failed=1
    def number():
        res=0
            error()
        first=1
        while 1:
            c=
                
                error()
            res= (res<<1)^int(c)
            next()
            first=0
         
    def factor():
        c=
        [MASK]
         
    def term():
        res=1
        while 1:
            res*=factor()
            c=
                
            next()
         
    def expr():
        res=0
        op="+"
        while 1:
                res+=term()
                res-=term()
            c=
                
            next()
            op=c
         
         
    lv=expr()
    next()
    rv=expr()
    for i in range(l):
        
    
         
     
def get(b):
    def read(cur):
            
             
         
     
for b in permutations(base, cnt):
    ans+=solve(get(b))
