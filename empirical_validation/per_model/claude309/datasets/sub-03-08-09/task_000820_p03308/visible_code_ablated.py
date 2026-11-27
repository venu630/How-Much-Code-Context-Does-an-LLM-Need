    """Splay木のノードを定義
    メンバ変数: 値、サイズ、親へのポインタ、左右の子へのポインタ
    """
          
          
              


    """Splay木を定義"""
          

    
        return self.get_ptr(ind, self.root).val
        
    
           
          

    
        return self.root.size if self.root is not None else 0

        """部分木の情報を更新する"""
          
        if ptr.left is not None:
              
        if ptr.right is not None:
              

        """スプレー操作を行うときの状況判定
        親が存在しない: 0
        左の兄弟が存在する: 1
        右の兄弟が存在する: -1
        """
        if ptr.parent is None:
            return 0
        if ptr.parent.left == ptr:
            return 1
        if ptr.parent.right == ptr:
            return -1

        """ptrが根になるようにスプレー操作を行う"""
        [MASK]
          

        """木の回転を行う"""
          
          
        if p.left == ptr:
              
              
              
        else:
              
              
              
        if pp is not None and pp.left == p:   
        if pp is not None and pp.right == p:   
          
          
        if c is not None:
              
        self.update(p)
        self.update(ptr)

        """ind番目のポインタを取得する"""
          
        while True:
            if ptr.left is None:
                  
            else:
                  
            if ind < l_size:
                  
            if ind == l_size:
                self.splay(ptr)
                return ptr
            if ind > l_size:
                  
                      

        if lroot is None:
              
            return rroot
        if rroot is None:
              
            return lroot
             
          
          
        self.update(lroot)
        return lroot
      
        if left_cnt == 0:
            return None, root
        if left_cnt == root.size:
            return root, None
           
          
          
          
          
        self.update(rroot)
        return lroot, rroot
      
        """ind番目の値valの要素を挿入する"""
            
          
        self.merge(self.merge(lroot, new_ptr), rroot)
    
        """indの要素を削除する"""
           
          
          
        if lroot is not None:
              
        if rroot is not None:
              
          
          
        self.update(root)
        return self.merge(lroot, rroot), root

        if self.root is None:
            self.insert(0, val)
            return
           
          
        while True:
            if val < ptr.val:
                if ptr.left is None:
                    self.insert(ind, val)
                    return
                  
            else:
                  
                if ptr.left is not None:
                      
                if ptr.right is None:
                    self.insert(ind, val)
                    return
                  


from statistics import median

n = int(input())
a = list(map(int,input().split()))

sp = SplayTree()
for i in range(n):
    sp.insert(i, a[i])
for i in range(n):
          

ave = int(median([sp[i] for i in range(n)]))
ans = 0

for i in range(n):
      
  
print(ans)