sys.setrecursionlimit(100000)
    return int(input())
    return list(map(int,input().split()))
    return float(input())
    return list(map(float,input().split()))
    return input().strip()
    return list(map(str,input().split()))
    print(*args, file=sys.stderr)
        s=time.time()
        ret=f(*args,**kwargs)
        e=time.time()
        error_print(e-s,'sec')
        return ret
    return wrap
@mt
        return [[INF, []]for _ in range(N+1)]
    dp=init()
    dp[0]= [0, []]
        tmp=deepcopy(dp)
            continue
            k=i+j
                break
                continue
            [MASK]
        dp=tmp
        return-1
    return' '.join(map(str,dp[N][1]))
    N,M=read_int_n()
    S=read_str()
    print(slv(N, M, S))
    main()