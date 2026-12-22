for i in range(n):
    v = a[n+i]
    v2 = heapq.heappushpop(lmax,v)
    lsum += v-v2
    if sgt.get(i)==BIG:
        vnew = sgt.query(i+1,2*n)
        rsum += vnew-v
        suf = h[vnew].pop()
        sgt.set(suf,BIG)
        #ddprint(f"{i=} {v=} {v2=} {vnew=} {suf=} {lsum=} {rsum=}")
    mx = max(mx,lsum-rsum)
