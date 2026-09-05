 
     
        
 
 
 
 




sys.setrecursionlimit()
    """
    以下のクエリを処理する
    1.update:  i番目の値をxに更新する
    2.query: 区間[l, r)の値とindex(同値があった場合は一番左)を得る
    """
        """
        :param n: 要素数(0-indexed)
        :param func: 値の操作に使う関数(min, max)
        :param init: 要素の初期値(単位元)
        """
        
        
        
        
            
        
          
          
            
            
        """
        i番目の値をxに更新
        :param i: index(0-indexed)
        :param x: update value
        """
        
        
            
            if self.func(self.tree[left], self.tree[right]) == self.tree[left]:
                
                
            else:
                
                
            
        """
        [a, b)の値を得る
        :param a: index(0-indexed)
        :param b: index(0-indexed)
        """
        
        
         
        [MASK]
         
    
    days[a].append(b)
    days[i].sort()
    if len(days[i]):
        sti.update(i,days[i][])
    
    if val == -INF:
        
    
    days[idx].pop()
    if len(days[idx]):
        sti.update(idx,days[idx][])
    else:
        sti.update(idx,)
