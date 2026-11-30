base = "=+-*()01"
s=input()
l = len(s)
mapping = {}
counter = {}
cnt = 0
for c in s:
        continue
        mapping[c]=cnt
        cnt+=1
    v=mapping[c]
    counter[v]=counter.get(v,0)+1
    print(0)
    exit(0)
    cur=failed=0
        nonlocal cur
        cur+=1
        nonlocal failed
        failed=1
        res=0
            error()
        first=1
        while 1:
            c=read(cur)
                break
                error()
            res= (res<<1)^int(c)
            next()
            first=0
        return res
        c=read(cur)
        [MASK]
        return number()
        res=1
        while 1:
            res*=factor()
            c=read(cur)
                break
            next()
        return res
        res=0
        op="+"
        while 1:
                res+=term()
                res-=term()
            c=read(cur)
                break
            next()
            op=c
        return res
        return 0
    lv=expr()
    next()
    rv=expr()
    for i in range(l):
        print(end=read(i))
    print(" ", lv, rv, failed)
        return lv==rv
    return 0
            return"$"
            return s[cur]
        return b[mapping[s[cur]]]
    return read
ans = 0
for b in permutations(base, cnt):
    ans+=solve(get(b))
print(ans)