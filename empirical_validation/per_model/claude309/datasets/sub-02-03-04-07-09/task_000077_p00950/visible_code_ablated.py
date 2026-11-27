from itertools import permutations
  input()
for c in s:
        
        mapping[c] = cnt
        cnt += 1
    v = mapping[c]
    counter[v] = counter.get(v, 0) + 1
    print(0)
    exit(0)

    cur = failed = 0
        nonlocal cur
        cur += 1
        nonlocal failed
        failed = 1
        res = 0
            error()
        first = 1
        while 1:
            c = read(cur)
                
                error()
            res = (res << 1) ^ int(c)
            next() 
            first = 0
         
        c = read(cur)
        [MASK]
         
        res = 1
        while 1:
            res *= factor()
            c = read(cur)
                
            next() 
         
        res = 0
        op = "+"
        while 1:
                res += term()
                res -= term()
            c = read(cur)
                
            next() 
            op = c
         
         
    lv = expr()
    next() 
    rv = expr()
    for i in range(l):
        print(end=read(i))
    print(" ", lv, rv, failed)
           
     

             
             
         
     

for b in permutations(base, cnt):
    ans += solve(get(b))
print(ans)