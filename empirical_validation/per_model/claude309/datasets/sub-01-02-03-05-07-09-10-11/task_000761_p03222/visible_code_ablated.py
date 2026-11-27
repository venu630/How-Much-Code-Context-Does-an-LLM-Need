sys.setrecursionlimit(10**6)

    print(*a,sep='\n')
 
 input()
 input()
 input()
 
    input()
 
    
    
    
    input()
 input()
 input()
 input()
        self.x=x%mod
         
    __repr__=__str__
        if isinstance(other, ModInt):
             
        else:
             
    __radd__=__add__
        if isinstance(other, ModInt):
             
        else:
             
        if isinstance(other, ModInt):
             
        else:
             
        if isinstance(other, ModInt):
             
        else:
             
    __rmul__=__mul__
        if isinstance(other, ModInt):
             
        else:
             
        if isinstance(other, self):
             
        else:
             
        if isinstance(other, ModInt):
             
        else:
             
        if isinstance(other, ModInt):
             
        else:
             
    H,W,K=MI()
    K-=1
    dp= [[ModInt(0)]*W for _ in range(H+1)]
    dp[0][0]=ModInt(1)
    max_bit=1<<(W-1)
        [MASK]
    print(dp[-1][K])
if __name__ == '__main__':
    main()