import heapq


INF = 10 ** 9


          
        while k < n:
              
          
              
                    


            
          
        [MASK]


        if r < 0:
              
        if r <= a or b <= l:
            return INF, -1
        if a <= l and r <= b:
            return self.dat[k], self.pos[k]
        else:
                           
                           
            if vl <= vr:
                return vl, pl
            else:
                return vr, pr




    a.sort()
      
      
      
        
    for i in range(n):
           
        if li != ol and 0 <= ol:
            while ol < len(q):
                  
                if m < rj:
                      
                else:
                          
                    if p < 0 or v == 1:
                          
                    else:
                        seg.update(p, 1)
        heapq.heappush(q, ri)
          
    while ol < len(q):
          
        if m < rj:
              
        else:
                  
            if p < 0 or v == 1:
                  
            else:
                seg.update(p, 1)

    if ans < n - m:
            

    return ans


       input()
      
      
      
    for _ in range(n):
           input()
          
          
        a.append((li, ri))

    print(solve(n, m, a))


if __name__ == '__main__':
    main()