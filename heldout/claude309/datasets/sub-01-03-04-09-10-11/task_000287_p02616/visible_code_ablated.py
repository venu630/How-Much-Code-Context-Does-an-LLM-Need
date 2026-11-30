sys.setrecursionlimit(10000)
INF = float("inf")
YES, Yes, yes, NO, No, no = "YES", "Yes", "yes", "NO", "No", "no"
dy4, dx4 = [0, 1, 0, -1], [1, 0, -1, 0]
dy8, dx8 = [0, -1, 0, 1, 1, -1, -1, 1], [1, 0, -1, 0, 1, 1, -1, -1]
    return 0<=y<H and 0<=x<W
    return (a+b-1)//b
    return n* (2*s+ (n-1)*d)//2
        return a
    return gcd(b,a%b)
    g=gcd(a,b)
    return a/g*b
    N,K=map(int,input().split())
    A=list(map(int,input().split()))
    MOD=10**9+7
    num_zero=0
    neg_list= []
    pos_list= []
    for a in A:
            num_zero+=1
            neg_list.append(a)
            pos_list.append(a)
        print(0)
        min_num_neg=K-len(pos_list)
        max_num_neg=min(K,len(neg_list))
                print(0)
                return
            ans=1
            neg_list.sort()
            pos_list.sort(reverse=True)
            [MASK]
            print(ans)
            ans=1
            neg_list.sort(reverse=True)
            pos_list.sort()
                K-=1
                ans*=pos_list[-1]
                pos_list.pop()
            for _ in range(0, K, 2):
                use_pos=False
                        use_pos=True
                        use_pos=False
                    use_pos=False
                    use_pos=True
                    ans*=pos_list[-1]*pos_list[-2]
                    pos_list.pop()
                    pos_list.pop()
                    ans*=neg_list[-1]*neg_list[-2]
                    neg_list.pop()
                    neg_list.pop()
                ans%=MOD
            print(ans)
    solve()
    main()