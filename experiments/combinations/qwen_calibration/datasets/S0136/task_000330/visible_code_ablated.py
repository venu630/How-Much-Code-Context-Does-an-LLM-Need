class SplayNode:
    """Splay木のノードを定義
    メンバ変数: 値、サイズ、親へのポインタ、左右の子へのポインタ
    """
    def __init__(self, val):
          
          
              


class SplayTree:
    """Splay木を定義"""
    def __init__(self):
          

    def __getitem__(self, ind: int):  # O(logN)
        return self.get_ptr(ind, self.root).val
        
    def __setitem__(self, ind: int, val):  # O(logN)
           
          

    def __len__(self):  # O(1)
        return self.root.size if self.root is not None else 0

    def update(self, ptr):
        """部分木の情報を更新する"""
          
              
              

    def state(self, ptr):
        """スプレー操作を行うときの状況判定
        親が存在しない: 0
        左の兄弟が存在する: 1
        右の兄弟が存在する: -1
        """
            return 0
            return 1
            return -1

    def splay(self, ptr):
        """ptrが根になるようにスプレー操作を行う"""
        [MASK]
          

    def rotate(self, ptr):
        """木の回転を行う"""
          
          
              
              
              
              
              
              
          
          
          
          
              
        self.update(p)
        self.update(ptr)

    def get_ptr(self, ind, root):
        """ind番目のポインタを取得する"""
          
        while True:
                  
                  
                  
                self.splay(ptr)
                return ptr
                  
                      

    def merge(self, lroot, rroot):
              
            return rroot
              
            return lroot
             
          
          
        self.update(lroot)
        return lroot
      
    def split(self, left_cnt, root):
            return None, root
            return root, None
           
          
          
          
          
        self.update(rroot)
        return lroot, rroot
      
    def insert(self, ind, val):
        """ind番目の値valの要素を挿入する"""
            
          
        self.merge(self.merge(lroot, new_ptr), rroot)
    
    def delete(self, ind):
        """indの要素を削除する"""
           
          
          
              
              
          
          
        self.update(root)
        return self.merge(lroot, rroot), root

    def add(self, val):
            self.insert(0, val)
            return
           
          
        while True:
                    self.insert(ind, val)
                    return
                  
                  
                      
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