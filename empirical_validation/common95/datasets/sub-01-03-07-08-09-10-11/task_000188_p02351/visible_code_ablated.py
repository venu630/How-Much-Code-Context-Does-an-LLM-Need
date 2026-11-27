input = sys.stdin.buffer.readline
sys.setrecursionlimit()

        """
        INPUT
        N [int] -> 全部0で初期化
        N [list] -> そのまま初期化
        """
        [MASK]
        
        for i in range(1, self.N):
            if i + (i & -i) > size:
                
             
        
        while i <= self.N:
            
            
        
        while i > 0:
            
            
         
        if val <= 0:
             
        
        
        while k:
            if i + k <= self.N and self.tree[i + k] < val:
                
                
            
         
        if val < 0:
             
        
        
        while k:
            if i + k <= self.N and self.tree[i + k] <= val:
                
                
            
         
        
        
        """
        閉区間[l, r]にxを加える
        """
        self.bit0.add(l, )
        self.bit0.add(,)
        self.bit1.add(l,x)
        self.bit1.add(,)
         
        """
        閉区間[l, r]にxを加える
        """
         
if __name__ == "__main__":
    input()
    
     
    for _ in range(Q):
        input()
        if T == 0:
            bit.RangeAdd(*arg)
        else:
            ans.append(bit.RangeSum(*arg))
    if ans:
        print(*ans, sep="\n")