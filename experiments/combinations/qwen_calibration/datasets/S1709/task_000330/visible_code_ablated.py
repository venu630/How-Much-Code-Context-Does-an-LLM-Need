    """Splay木のノードを定義
    メンバ変数: 値、サイズ、親へのポインタ、左右の子へのポインタ
    """
        
        
        
    """Splay木を定義"""
        
    # O(logN)
        return self.get_ptr(ind,self.root).val
    # O(logN)
        
        
    # O(1)
        return self.root.size if self.root is not None else 0
        """部分木の情報を更新する"""
        
            
            
        """スプレー操作を行うときの状況判定
        親が存在しない: 0
        左の兄弟が存在する: 1
        右の兄弟が存在する: -1
        """
            return 0
            return 1
            return-1
        """ptrが根になるようにスプレー操作を行う"""
        [MASK]
        
        """木の回転を行う"""
        
        
            
            
            
            
            
            
        
        
        
        
            
        self.update(p)
        self.update(ptr)
        """ind番目のポインタを取得する"""
        
        while True:
                
                
                
                self.splay(ptr)
                return ptr
                
                
            
            return rroot
            
            return lroot
        
        
        
        self.update(lroot)
        return lroot
            return None,root
            return root,None
        
        
        
        
        
        self.update(rroot)
        return lroot,rroot
        """ind番目の値valの要素を挿入する"""
        
        
        self.merge(self.merge(lroot,new_ptr),rroot)
        """indの要素を削除する"""
        
        
        
            
            
        
        
        self.update(root)
        return self.merge(lroot,rroot),root
            self.insert(0,val)
            return
        
        
        while True:
                    self.insert(ind,val)
                    return
                
                
                    
                    self.insert(ind,val)
                    return
                
n=int()
a=list(map(int,.split()))
sp = SplayTree()
for i in range(n):
    sp.insert(i,a[i])
for i in range(n):
     
ave = int(median([sp[i] for i in range(n)]))
ans = 0
for i in range(n):
  
