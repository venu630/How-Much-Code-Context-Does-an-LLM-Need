sys.setrecursionlimit(10**7)
    sys.stdin.readline()
    sys.stdin.readline()
    sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 input()
 print(s, flush=True)
    rr= []
        ss= [S()for _ in range(n)]
        cs=set()
        nz=set()
            cs|=set([c for c in s])
            if len(s) > 1:
                nz.add(s[0])
        l=len(cs)
        ci= {}
        cw= [0]*l
            if c in nz:
                nz.add(i)
            ci[c]=i
            w=1
                cw[ci[c]]+=w
                w*=10
        w=1
            cw[ci[c]]-=w
            w*=10
        r=0
        al=l//2
        bl=l-al
        cwa=cw[:al]
        cwb=cw[al:]
            ad=collections.defaultdict(int)
            bd=collections.defaultdict(int)
                tw=0
                    tw+=cwa[i]*a[i]
                ad[tw]+=1
            _b= [_ for _ in range(1,10)if _ not in _a]
                tw=0
                    tw+=cwb[i]*b[i]
                bd[tw]+=1
            aa=sorted(ad.items())
            ba=sorted(bd.items(),reverse=True)
            aal=len(aa)
            bal=len(ba)
            ai=bi=0
            [MASK]
        zl= [_ for _ in range(l)if _ not in nz][::-1]
        al=l-len(zl)
        bl=l-al
        if al == 0 or bl < 2:
            cws= [cw[i+1]-cw[i]for i in range(l-1)]
                tw=0
                    tw+=cw[i]*a[i]
                zz=l-1
                        zz-=1
                        tw+=cws[zz]*a[zz]
                    if tw == 0:
                        r+=1
        else:
            cwa=cw[:al]
            cwb=cw[al:]
            zl= [_-al for _ in zl]
                ad=collections.defaultdict(int)
                bd=collections.defaultdict(int)
                    tw=0
                        tw+=cwa[i]*a[i]
                    ad[tw]+=1
                _b= [_ for _ in range(1,10)if _ not in _a]
                cws= [cwb[i+1]-cwb[i]for i in range(bl-1)]
                    tw=0
                        tw+=cwb[i]*b[i]
                    zz=bl-1
                            zz-=1
                            tw+=cws[zz]*b[zz]
                        bd[tw]+=1
                aa=sorted(ad.items())
                ba=sorted(bd.items(),reverse=True)
                aal=len(aa)
                bal=len(ba)
                ai=bi=0
                    t=aa[ai][0]+ba[bi][0]
                    if t == 0:
                        r+=aa[ai][1]*ba[bi][1]
                        ai+=1
                        bi+=1
                    elif t < 0:
                        ai+=1
                    else:
                        bi+=1
         
        n=I()
        if n == 0:
            
        rr.append(f(n))
    
print(main())