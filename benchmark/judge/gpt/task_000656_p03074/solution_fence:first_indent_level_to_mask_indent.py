import heapq
import sys
sys.setrecursionlimit(10**9)

def mi(): return map(int,input().split())
def ii(): return int(input())
def isp(): return input().split()
def deb(text): print("-------\n{}\n-------".format(text))


INF = 10**20
def main():
    N,K=mi()
    S_t = list(input())
    S = ["1"] + S_t + ["1","X"]

    one_count = 0
    zero_count = 0
    in_one_seq = True

    arc = []
    for s in S:
        if s == "X":
            arc.append(one_count)
            break

        if s == "1":
            if in_one_seq:
                one_count += 1
            else:
                arc.append(zero_count)
                zero_count = 0
                one_count = 1
                in_one_seq = True
        else:
            if in_one_seq:
                arc.append(one_count)
                one_count = 0
                zero_count = 1
                in_one_seq = False
            else:
                zero_count += 1
    


    if arc[0] == 1:
        arc[0] = 0
    else:
        arc[0] -= 1
    
    if arc[-1] == 1:
        arc[-1] = 0
    else:
        arc[-1] -= 1
    
    X = [] # (score,l,r,count,j)
    Y = []
    for i in range(len(arc)):
        if i % 2 == 0: continue
        l = arc[i-1]
        r = arc[i+1]
        score = l + r + arc[i]
        count = arc[i]
        j = len(X)
        X.append((-1*score,l,r,count,j))
        Y.append((-1*score,l,r,count,j))
    
    heapq.heapify(Y) # Yは最大スコアのindexを吐く

    # print("Y:",Y)
    # print(X)

    if len(Y) == 0:
        print(len(S_t))
        exit()
        
    for i in range(K):
        if len(Y) == 0: break
        y,_,_,_,j = heapq.heappop(Y)
        mx_score,_,_,_,_ = X[j]
        
        # print(y,j)
        if 0 <= j-1:
            if X[j-1] in Y:
                Y.remove(X[j-1])

                l = X[j-1][1]
                r = -1 * mx_score
                count = X[j-1][3]

                X[j-1] = (-(l+r+count),l,r,count,X[j-1][4])
                heapq.heappush(Y,X[j-1])
            
        if j+1 < len(X):
            if X[j+1] in Y:
                Y.remove(X[j+1])

                l = -1 * mx_score
                r = X[j+1][2]
                count = X[j+1][3]

                X[j+1] = (-(l+r+count),l,r,count,X[j+1][4])
                heapq.heappush(Y,X[j+1])

        # print(X)
        # print("Y:",Y)
        
        
    # print(Y)
    if len(Y) == 0:
        print(len(S_t))
    else:
        mx = heapq.heappop(Y)
        l = mx[1]
        r = mx[2]
        print(max(l,r))
        


    





if __name__ == "__main__":
    main()
