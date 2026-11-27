import heapq
import sys
sys.setrecursionlimit()

def mi(): return map(int,input().split())
def ii(): return int(input())
def isp(): return input().split()
def deb(text): print("-------\n{}\n-------".format(text))


INF = 10**20
def main():
    
      input()
          

      
      
      

      
    for s in S:
        if s == "X":
            arc.append(one_count)
            break

        [MASK]
    


    if arc[0] == 1:
          
    else:
          
    
    if arc[-1] == 1:
          
    else:
          
    
       # (score,l,r,count,j)
      
    for i in range(len(arc)):
        if i % 2 == 0: continue
          
          
              
          
          
        X.append((,l,r,count,j))
        Y.append((,l,r,count,j))
    
    heapq.heapify(Y) # Yは最大スコアのindexを吐く

    # print("Y:",Y)
    # print(X)

    if len(Y) == 0:
        print(len(S_t))
        exit()
        
    for i in range(K):
        if len(Y) == 0: break
          
          
        
        # print(y,j)
        if 0 <= j-1:
            if X[j-1] in Y:
                Y.remove(X[])

                  
                    
                  

                  
                heapq.heappush(Y,X[])
            
        if j+1 < len(X):
            if X[j+1] in Y:
                Y.remove(X[])

                    
                  
                  

                  
                heapq.heappush(Y,X[])

        # print(X)
        # print("Y:",Y)
        
        
    # print(Y)
    if len(Y) == 0:
        print(len(S_t))
    else:
          
          
          
        print(max(l,r))
        


    





if __name__ == "__main__":
    main()