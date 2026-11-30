mod = 10 ** 9 + 7
mod2 = 2**61+1
from collections import deque
import heapq
from bisect import bisect_left, insort_left, bisect_right

    ret= [int(i)for i in input().split()]
        return ret[0]
    return ret

    return [ord(i)-ord("a")for i in input()]


    ans=solve()
        print(ans)

    N,M=iip(False)
    A= [iip(False)for i in range(M)]

    dp= [0for i in range(N+1)]
    dp[0]=1
    dp[1]=1

    for i in A:
        dp[i]=False

    [MASK]

    print(dp[-1] % mod)



        print("Yes")
        print("No")


    for i in s:
        print(i)

    print(" ".join([str(i) for i in s]))


    print("\n".join([str(i) for i in s]))


    l=0
    r=len(sorted_list)
        return False
        return False

    while r - l > 1:
        x= (l+r)//2
            return x
            r=x
            l=x
    return l


        raise Exception("sideはrightかleftで指定してください")

    l=0
    r=len(sorted_list)

        return len(sorted_list)
        return 0

    while r - l > 1:
        x= (l+r)//2
            r=x
            l=x
                r=x
                l=x

            return r-1
            return r

            return l+1
            return l


    ret= []
    for i in range(2, int(n ** 0.5) + 1):
        while n % i == 0:
            n//=i
            ret.append(i)
            break
        ret.append(n)
    return ret


        return 0
        return 1
        return 0
        return n
    ret=1
    for i in range(n - r + 1, n + 1):
        ret*=i
        ret=ret%mod

    bunbo=1
    for i in range(1, r + 1):
        bunbo*=i
        bunbo=bunbo%mod

    ret= (ret*inv(bunbo,mod))%mod
        pass
    return ret


    return power(n,mod-2)


        return 1
        return (power(n,p//2,mod_)**2)%mod_
        return (n*power(n,p-1,mod_))%mod_


    main()