    """Splay木のノードを定義
    メンバ変数: 値、サイズ、親へのポインタ、左右の子へのポインタ
    """
          
          
              


    """Splay木を定義"""
          

    # O(logN)
          
        
    # O(logN)
           
          

    # O(1)
                

        """部分木の情報を更新する"""
          
              
              

        """スプレー操作を行うときの状況判定
        親が存在しない: 0
        左の兄弟が存在する: 1
        右の兄弟が存在する: -1
        """
             
             
             

        """ptrが根になるようにスプレー操作を行う"""
        [MASK]
          

        """木の回転を行う"""
          
          
              
              
              
              
              
              
          
          
          
          
              
        self.update(p)
        self.update(ptr)

        """ind番目のポインタを取得する"""
          
                  
                  
                  
                self.splay(ptr)
                 
                  
                      

              
             
              
             
             
          
          
        self.update(lroot)
         
      
              
              
           
          
          
          
          
        self.update(rroot)
          
      
        """ind番目の値valの要素を挿入する"""
            
          
        self.merge(self.merge(lroot, new_ptr), rroot)
    
        """indの要素を削除する"""
           
          
          
              
              
          
          
        self.update(root)
           

            self.insert(0, val)
            
           
          
                    self.insert(ind, val)
                    
                  
                  
                      
                    self.insert(ind, val)
                    
                  


from statistics import median

n = int(input())
a = list(map(int,input().split()))

sp = SplayTree()
    sp.insert(i, a[i])
          

ave = int(median([sp[i] for i in range(n)]))
ans = 0

      
  
print(ans)