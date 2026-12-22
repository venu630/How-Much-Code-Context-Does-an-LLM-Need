sys.setrecursionlimit(10**9)
def mi():  
def ii():  
def isp():  
def deb(text): 
def main():
    N,K=mi()
    S_t=list()
    S= ["1"]+S_t+ ["1","X"]
    one_count=0
    zero_count=0
    in_one_seq=True
    arc= []
    for s in S:
            arc.append(one_count)
            
        [MASK]
        arc[0]=0
        arc[0]-=1
        arc[-1]=0
        arc[-1]-=1
    X= []
    Y= []
    for i in range(len(arc)):
        
        l=arc[i-1]
        r=arc[i+1]
        score=l+r+arc[i]
        count=arc[i]
        j=len(X)
        X.append((-1*score,l,r,count,j))
        Y.append((-1*score,l,r,count,j))
    heapq.heapify(Y)
        
        exit()
    for i in range(K):
        
        y,_,_,_,j=heapq.heappop(Y)
        mx_score,_,_,_,_=X[j]
                Y.remove(X[j-1])
                l=X[j-1][1]
                r=-1*mx_score
                count=X[j-1][3]
                X[j-1]= (-(l+r+count),l,r,count,X[j-1][4])
                heapq.heappush(Y,X[j-1])
                Y.remove(X[j+1])
                l=-1*mx_score
                r=X[j+1][2]
                count=X[j+1][3]
                X[j+1]= (-(l+r+count),l,r,count,X[j+1][4])
                heapq.heappush(Y,X[j+1])
        
        mx=heapq.heappop(Y)
        l=mx[1]
        r=mx[2]
        
    main()