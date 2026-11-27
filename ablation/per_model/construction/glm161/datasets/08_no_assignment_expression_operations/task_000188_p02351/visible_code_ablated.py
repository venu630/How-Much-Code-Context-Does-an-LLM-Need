import sys
input = sys.stdin.buffer.readline
sys.setrecursionlimit(  )


class BinaryIndexTree:  # 1-indexed
    def __init__(self, N):
        """
        INPUT
        N [int] -> 全部0で初期化
        N [list] -> そのまま初期化
        """
        [MASK]

    def _init(self):
            
        for i in range(1, self.N):
            if i + (i & -i) > size:
                continue
                  

    def add(self, i, x):
          
        while i <= self.N:
              
                

    def sum(self, i):
          
        while i > 0:
              
                
        return res

    def lower_bound(self, val):
        if val <= 0:
            return 0
          
            
        while k:
            if i + k <= self.N and self.tree[i + k] < val:
                    
                  
              
        return i + 1

    def upper_bound(self, val):
        if val < 0:
            return 0
          
            
        while k:
            if i + k <= self.N and self.tree[i + k] <= val:
                    
                  
              
        return i + 1


class RangeSumAdd:
    def __init__(self, N):
          
          

    def RangeAdd(self, l, r, x):
        """
        閉区間[l, r]にxを加える
        """
        self.bit0.add(l,     )
        self.bit0.add(  ,   )
        self.bit1.add(l, x)
        self.bit1.add(  , )

    def getSum(self, i):
        return self.bit0.sum(i) + i * self.bit1.sum(i)

    def RangeSum(self, l, r):
        """
        閉区間[l, r]にxを加える
        """
        return self.getSum(r)-self.getSum(l-1)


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