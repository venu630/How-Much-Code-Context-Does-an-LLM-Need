base = "=+-*()01"
s=
l = len(s)
mapping = {}
counter = {}
cnt = 0
for c in s:
    if c in base:
        
    if c not in mapping:
        mapping[c]=cnt
        cnt+=1
    v=mapping[c]
    counter[v]=counter.get(v,0)+1
if cnt > 8:
    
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
        if read(cur) not in "01":
            error()
        first=1
        while 1:
            c=
            if c not in "01":
                
            if not first and res == 0:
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
            if c != "*":
                
            next()
         
    def expr():
        res=0
        op="+"
        while 1:
            if op == "+":
                res+=term()
            else:
                res-=term()
            c=
            if c not in "+-":
                
            next()
            op=c
         
    if sum(read(i) == "=" for i in range(l)) != 1:
         
    lv=expr()
    next()
    rv=expr()
    for i in range(l):
        
    
    if not failed and cur == l:
         
     
def get(b):
    def read(cur):
        if l <= cur:
            
        if s[cur] in base:
             
         
     
ans = 0
for b in permutations(base, cnt):
    ans+=solve(get(b))
