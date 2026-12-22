class LazySegmentTree:
    def __init__(self, data, default=0, func=max):
        """initialize the lazy segment tree with data"""
          
          

          
                
              

              
              
        for i in reversed(range(_size)):
                     

    def __len__(self):
        return self._len

    def _push(self, idx):
        """push query on idx to its children"""
            

               
                   
               
                   

    def _update(self, idx):
        """updates the node idx to know of all queries applied to it via its ancestors"""
        for i in reversed(range(1, idx.bit_length())):
            self._push(  )

    def _build(self, idx):
        """make the changes to idx be known to its ancestors"""
          
        while idx:
              
                        
            
              

    def update(self, start, stop, value):
        """lazily update [start, stop)"""
              
              
        [MASK]

        self._build(start_copy)
        self._build(  )

    def query(self, start, stop, default=0):
        """func of data[start, stop)"""
          
          

        self._update(start)
        self._update(  )

          
        while start < stop:
                   
                  
                  
                   
              
              
        return res

    def __repr__(self):
        return "LazySegmentTree({0})".format(self.data)


def solve(N, Q, queries):
      
        
          
          
    for t, x in queries:
        assert   
          
              
                   
            assert   
              
            assert   
            cols.update(c,   , N)
            rows.update(0, removed,   )
              
                   
            assert   
              
            assert   
            rows.update(r,   , N)
            cols.update(0, removed,   )
    return total


    import random

    random.seed(0)
    for _ in range(100):
        print(_)
           
          
        for i in range(2, N):
            queries.append((1, i))
            queries.append((2, i))

        random.shuffle(queries)
                
          
        print(queries)
        solve(N, len(queries), queries)


N, Q = [int(x) for x in input().split()]
queries = [[int(x) for x in input().split()] for i in range(Q)]

print(solve(N, Q, queries))