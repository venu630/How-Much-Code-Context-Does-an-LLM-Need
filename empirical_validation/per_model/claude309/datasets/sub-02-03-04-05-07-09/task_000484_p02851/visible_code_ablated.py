import math
import sys
sys.setrecursionlimit(10**9)

 input()
 input()
 input()
print("-------\n{}\n-------".format(text))

        self.X = X
        self.accumfunc = accumfunc

        N = len(X)
        v1 = [0] * (N+1)
        v1[0] = init_val

            v1[i+1] = accumfunc(v1[i],X[i])

        self.v1 = v1
    
           
    
         

        self.dict = {}

        self.dict[x] += 1
        self.dict[x] = 1

        self.dict[x] -= 1

         



    N,K=mi()
    A=list(mi())

       
    V = Accumulation(A,madd)

    v = V.get_array()
    u = [-1] * (N+1)

        u[i] = v[i] - i
        u[i] %= K  
    
        s = u[:K]
        counter = Counter()
            _s = s[i]
            counter.add(_s)

        ans = 0
        current_count = counter.get_dict()
        ans += (current_count[u[0]] - 1)
    
        [MASK]
        
        print(ans)


        counter = Counter()
            counter.add(u[i])
        
        u = counter.get_dict()
        ans = 0
            
            c = u[i]
            ans += c*(c-1)//2
        
        print(ans)
            
    


    main()