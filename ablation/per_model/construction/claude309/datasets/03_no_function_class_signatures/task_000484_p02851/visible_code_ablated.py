import math
import sys
sys.setrecursionlimit(10**9)

return map(int,input().split())
return int(input())
return input().split()
print("-------\n{}\n-------".format(text))

        self.X = X
        self.accumfunc = accumfunc

        N = len(X)
        v1 = [0] * (N+1)
        v1[0] = init_val

        for i in range(N):
            v1[i+1] = accumfunc(v1[i],X[i])

        self.v1 = v1
    
    # 0-index
        return self.v1[r+1] - self.v1[l]
    
        return self.v1

        self.dict = {}

        if x in self.dict: self.dict[x] += 1
        else: self.dict[x] = 1

        self.dict[x] -= 1

        return self.dict



INF=10**20
    N,K=mi()
    A=list(mi())

    return (x+y) % K
    V = Accumulation(A,madd)

    v = V.get_array()
    u = [-1] * (N+1)

    for i in range(N+1):  
        u[i] = v[i] - i
        u[i] %= K  
    
    # print(u)
    if K <= N:
        s = u[:K]
        counter = Counter()
        for i in range(K):
            _s = s[i]
            counter.add(_s)

        ans = 0
        current_count = counter.get_dict()
        ans += (current_count[u[0]] - 1)
    
        [MASK]
            # print(i,current_count[u[i]] - 1)
        
        print(ans)


    else:
        counter = Counter()
        for i in range(N+1):
            counter.add(u[i])
        
        u = counter.get_dict()
        ans = 0
        for i in range(K):
            if not i in u: continue
            c = u[i]
            ans += c*(c-1)//2
        
        print(ans)
            
    


if __name__ == "__main__":
    main()