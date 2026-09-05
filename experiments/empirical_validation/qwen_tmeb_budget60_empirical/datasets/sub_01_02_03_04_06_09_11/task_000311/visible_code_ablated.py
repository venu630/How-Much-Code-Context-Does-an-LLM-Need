

sys.setrecursionlimit(2147483647)


return int()


return map(int,.split())


return [int(i)for i in .split()]


return [int(i)-1for i in .split()]


return [ord(i)-97for i in ]


return chr(nn+97)


return .rstrip()


        


sys.setrecursionlimit(10**6)


    N=int()
    number=str(N)
    L=len(number)
    dp= [[[[[0for t in range(2)]
                for f in range(2)]
                for s in range(2)]
                for smaller in range(2)]
                for j in range(L+1)]

    n= []
    for i in range(L):
        n.append(int(number[i]))

    dp[0][0][0][0][0]=1

    for k in range(L):
        for smaller in range(2):
            for s in range(2):
                for f in range(2):
                    for t in range(2):
                        li= [0,7,5,3]if smaller else [q for q in [0,7,5,3]if q<=n[k]]
                        for m in li:
                                    dp[k+1][smaller or m<n[k]][s==1or m==7][f==1or m==5][t==1or m==3]+=dp[k][smaller][s][f][t]
                                    dp[k+1][smaller or m<n[k]][s==1or m==7][f==1or m==5][t==1or m==3]+=dp[k][smaller][s][f][t]
                                    dp[k+1][smaller or m<n[k]][s==1or m==7][f==1or m==5][t==1or m==3]+=dp[k][smaller][s][f][t]
                                    dp[k+1][smaller or m<n[k]][s==1or m==7][f==1or m==5][t==1or m==3]+=dp[k][smaller][s][f][t]
                            [MASK]

    


    main()