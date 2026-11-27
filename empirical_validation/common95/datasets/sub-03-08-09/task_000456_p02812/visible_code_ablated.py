from collections import defaultdict, deque
from heapq import heappush, heappop
from bisect import bisect_left, bisect_right
import sys
import random
import itertools
import math
sys.setrecursionlimit()
input = sys.stdin.readline
sqrt = math.sqrt


return list(map(int, input().split()))


return list(map(float, input().split()))


return list(map(lambda x: int(x)-1, input().split()))


return int(input())


return float(input())


return list(map(list, input().split()))


return list(input().rstrip())


return [II() for _ in range(n)]


return [LI() for _ in range(n)]


return [IF() for _ in range(n)]


return [LI() for _ in range(n)]


return [LI_() for _ in range(n)]


return [S() for _ in range(n)]


return [LS() for _ in range(n)]


    if y == 0:
        return x
    return gcd(y, x % y)


    return [i for i, _x in enumerate(l) if _x == x]


    for i in range(2, int(sqrt(x)+1)):
        if x % i == 0:
            return False
    return True


mod = 1000000007
inf = float('INF')


      

    if (500*K>=X):
        print('Yes')
    else:
        print('No')


    return



    
    input()
    
    [MASK]
    print(ans)



    return



      input()
      

      
    for x in range(1 << (len(S)-1)):
          
        for i in range(len(S)-1):
            if(x & (1 << i)):
                  
                  
            else:
                  
          
    print(tmp)

    return


    if (x == 0):
        return 0
    return flagcounter(x >> 1)+(x & 1)


      
    if X == 2:
        print(2)
        return
    while(1):
        if sosu(X):
            print(X)
            return
          

    return


       
        
    input()
      
    for j in range(K):
        if T[j] == 'r':
              
        if T[j] == 'p':
              
        if T[j] == 's':
              
      
    

    for i in range(K, N):
        if T[j] == T[i]:
            if i+K>=N:
                  
                continue
            
              
            continue
        if T[i] == 'r':
              
        if T[i] == 'p':
              
        if T[i] == 's':
              
          
    print(ans)
    return



       
      
      
    if MAX < K:
        print(0)
        return
      
      
    for i in range(N):
          
        if (Temp >= K):
              
        else:
              
            break
      
      
    for k in range(N):
          
          
          

        for j in range(N):
              
            if (Temp >= K):
                  

            elif(c < ckeep and i >= 0):
                  
                  
                break
            else:
                  
                break
              
        if i < 0:
            break
          
    print(ans)

    return



      
      
    A.sort(reverse=True)
    
    for i in range(1,N+1):
        
    
    for i in range(N):
        
    for i in range(len(D)-1,0,-1):
        
    
    
    while r-l>1:
        
        
        for i in range(N):
            
        if s>=M:
            
        else:
            
    
    
    for i in range(N):
        
        
        
        
    
    print(ans)

    
    return



       

        
        
    for i in range(M):
           
          
          
            
        for k in c:
                
          
           
        
         
      
      

      
    for s in range(int(bint, 2) + 1):
        for i in range(M):
                
                
               
    print(-1) if(  ) else print(dp[-1])

    return



      

    pass


if __name__ == '__main__':

    B()