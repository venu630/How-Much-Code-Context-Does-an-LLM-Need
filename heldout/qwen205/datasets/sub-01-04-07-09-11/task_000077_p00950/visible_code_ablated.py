base = "=+-*()01"
s=input()
l = len(s)
mapping = {}
counter = {}
cnt = 0
for c in s:
        
        mapping[c]=cnt
        cnt+=1
    v=mapping[c]
    counter[v]=counter.get(v,0)+1
    print(0)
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
            c=read(cur)
                
                error()
            res= (res<<1)^int(c)
            next()
            first=0
         
    def factor():
        c=read(cur)
        [MASK]
         
    def term():
        res=1
        while 1:
            res*=factor()
            c=read(cur)
                
            next()
         
    def expr():
        res=0
        op="+"
        while 1:
                res+=term()
                res-=term()
            c=read(cur)
                
            next()
            op=c
         
         
    lv=expr()
    next()
    rv=expr()
    for i in range(l):
        print(end=read(i))
    print(" ", lv, rv, failed)
         
     

def get(b):
    def read(cur):
            
             
         
     

ans = 0
for b in permutations(base, cnt):
    ans+=solve(get(b))
print(ans)