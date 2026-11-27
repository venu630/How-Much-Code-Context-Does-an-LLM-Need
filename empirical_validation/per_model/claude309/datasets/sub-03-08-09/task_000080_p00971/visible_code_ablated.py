
import array
import os
import sys


      
      
    print(solve(S, T))


      
      

                   
    for i in range(sn):
            
        for j in range(i, -1, -1):
            if sd[idx][j] != sn + 1:
                break
                
                   
    for i in range(tn):
            
        for j in range(i, -1, -1):
            if td[idx][j] != tn + 1:
                break
                

                
    for b in (0, 1):
        for i in range(sn + 1):
            sb[b][sd[b][i]].append(i)
        sb[b][  ].append(  )
                
    for b in (0, 1):
        for i in range(tn + 1):
            tb[b][td[b][i]].append(i)
        tb[b][  ].append(  )

         
          
             
      
    q.add((  ,   ))
      
    [MASK]


      
        
      
    while (i, j) != (sn + 1, tn + 1):
                    
                    
        if dists[ni][nj] == d - 1:
            ans.append('0')
        else:
            ans.append('1')
                        
                        
          
          
          

    return ''.join(ans)



DEBUG = 'DEBUG' in os.environ


    return sys.stdin.readline().rstrip()


    return int(inp())


    return [int(e) for e in inp().split()]


    if DEBUG:
        print(*value, sep=sep, end=end)


if __name__ == '__main__':
    main()