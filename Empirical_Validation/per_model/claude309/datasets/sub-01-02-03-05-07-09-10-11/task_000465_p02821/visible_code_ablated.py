sys.setrecursionlimit(100000)
     input()
     input()
     input()
     input()
     input()
     input()
    print(*args, file=sys.stderr)
        s=time.time()
        ret=f(*args,**kwargs)
        e=time.time()
        error_print(e-s,'sec')
         
     
    r=2
    ret=1
        ret*=i
        ret//=i
     
        self.__func=func
            mid= (lo+hi)//2
            if self.__func(mid) < x:
                lo=mid+1
            else:
                hi=mid
         
            mid= (lo+hi)//2
            if x < self.__func(mid):
                hi=mid
            else:
                lo=mid+1
         
@mt
    A.sort(reverse=True)
    b=Bisect(f)
    i=b.bisect_left(M,1,N)
    if f(i) != M:
        i-=1
    l=f(i)
    ans=0
        ans+=A[j]*2
        ans+=A[j]* (i-1)
    rem=M-l
    j=0
    [MASK]
     
    N,M=read_int_n()
    A=read_int_n()
    print(slv(N, M,A))
if __name__ == '__main__':
    main()