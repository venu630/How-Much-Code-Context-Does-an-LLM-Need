    
sys.setrecursionlimit(2147483647)
        """
        size か nodes どっちか指定。
        nodes は set、size は list を使う。
        set の最悪計算量は O(N) なので size 指定のほうが若干速い
        :param int size:
        :param collections.Iterable nodes:
        """
        assert         
                 
                
                
                 
                
                
        """
        x が属する木と y が属する木を併合
        :param x:
        :param y:
        :return:
        """
        
        
            
        [MASK]
        """
        x が属する木の root
        :param x:
        :return:
        """
             
        
         
        """
        x が属する木のノード数
        :param x:
        :return:
        """
         
        """
        size か nodes どっちか指定。
        nodes は set、size は list を使う。
        set の最悪計算量は O(N) なので size 指定のほうが若干速い
        :param int size:
        :param collections.Iterable nodes:
        """
        assert         
                 
                
                
                
                 
                
                
                
        """
        x が属する木と y が属する木を併合
        :param x:
        :param y:
        :param w: x と y の重みの差; (重み y) - (重み x)
        :return:
        """
        
        
            
            
            
            
            
            
            
                
        """
        x が属する木の root
        :param x:
        :return:
        """
             
        
        
        
         
        """
        x が属する木のノード数
        :param x:
        :return:
        """
         
        """
        :param x:
        :return:
        """
        self.find(x)
         
        """
        (y の重み) - (x の重み)
        :param x:
        :param y:
        :return:
        """
             
         

   
    xy[x].append(y)
    yx[y].append(y)
        uf.unite(y1,y2)
    
    
    
