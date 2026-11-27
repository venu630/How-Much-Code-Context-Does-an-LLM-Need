class LazySegmentTree:
    """
    op: 区間取得クエリでreduceする際に使う演算子
    apply: 更新則の(n回)適用
    comp: 更新則の合成
    rep: f(x,m)+f(y,m) != f(x+y,m)となる場合に、m^nを高速に計算する用
    
    range_query: reduce(op, (apply(x,m) for x,m in zip(X,M)))
    
    満たすべき性質:
    
    集合X (要素)
    op[+]: X,X -> X
    (X, op)はモノイド
    
    集合M (更新則)
    comp[*]: M,M -> M
    (M, compose)はモノイド
    
    apply[f(x,m,n)]: X,M,Z+ -> X
    (Z+は区間長)
    
    f(x,e_M,n) = x
    f(x,m*n,p) = f(f(x,m,p),n,p)
    f(x,m,p)+f(y,m,q) = f(x+y,m,p+q)
    
    参考: https://algo-logic.info/segment-tree/#toc_id_3
    """
    @classmethod
    def all_identity(cls, op, op_e, comp, comp_e, apply, size):
            
        return cls(
            op,
            op_e,
            comp,
            comp_e,
            apply,
            [op_e]*size,
            [comp_e]*size
        )

    @classmethod
    def from_initial_data(cls, op, op_e, comp, comp_e, apply, data):
            
          
          

        for i in reversed(range(size)):
              
        return cls(
            op,
            op_e,
            comp,
            comp_e,
            apply,
            temp,
            [comp_e]*size
        )

    # これ使わずファクトリーメソッド使いましょうね
    def __init__(self, op, op_e, comp, comp_e, apply, data, lazy):
          
          
          
          
          
          
          
          
          
          
          
    
    def _update_indices(self, i, l):
          
          
        for k in reversed(range(self.depth)):
                    
              
    
    
    def _propagate_top_down(self):
          
          
          
          
          
            
        
        for i,j in zip(self._l_indices, self._r_indices):
            if i > 0:
                  
                if temp != comp_e:
                      
                        
                          
                       
                        
                       
                        
            if i < j:
                  
                if temp != comp_e:
                      
                        
                          
                       
                        
                       
                        
              
            
    def _propagate_bottom_up(self):
          
          
        for i,j in zip(reversed(self._l_indices), reversed(self._r_indices)):
            if i > 0:
                  
            if i < j:
                  
    
    def update_interval(self, l, r, m):
          
          
          
          
        
          
          
        self._update_indices(l, self._l_indices)
        self._update_indices(r, self._r_indices)
        self._propagate_top_down()
          
        [MASK]
        self._propagate_bottom_up()
    
    def get_interval(self, l, r):
          
          
        
          
          
        self._update_indices(l, self._l_indices)
        self._update_indices(r, self._r_indices)
        self._propagate_top_down()
        
          
          
        while l < r:
            if l & 1:
                   
                  
            if r & 1:
                  
                   
              
              
        return op(lx,rx)




import sys
read = sys.stdin.buffer.read
readline = sys.stdin.buffer.readline

from operator import add

if __name__ == '__main__':
      readline()
      read()

      
        
        
                
        
                
        

    try:
        while True:
              
            if mode:
                   
                print(seg.get_interval(l,r))
            else:
                    
                seg.update_interval(l,r,x)
    except StopIteration:
        pass