import math
import sys
sys.setrecursionlimit(10**9)



def mi(): return map(int,input().split())


def ii(): return int(input())


def isp(): return input().split()


def deb(text): print("-------\n{}\n-------".format(text))

# ... 


    def __init__(self,X,accumfunc,init_val=0):

    # ... 

    # 0-index


    def query(self,l,r):
        return self.v1[r+1] - self.v1[l]


    
    def get_array(self):
        return self.v1

# ... 




    def add(self,x):
        if x in self.dict: self.dict[x] += 1
        else: self.dict[x] = 1



    def decrement(self,x):
        self.dict[x] -= 1



    def get_dict(self):
        return self.dict



INF=10**20


def main():
    N,K=mi()
    A=list(mi())


 
    def madd(x,y): return (x+y) % K
    V = Accumulation(A,madd)
 

    # ... 

    for i in range(N+1):  
        u[i] = v[i] - i
        u[i] %= K  
    

    # print(u)
    if K <= N:
        s = u[:K]
        counter = Counter()
        for i in range(K):
            _s = s[i]
            counter.add(_s)
 

    # ... 

        [MASK]
            # print(i,current_count[u[i]] - 1)
        

        print(ans)
 


    else:
        counter = Counter()
        for i in range(N+1):
            counter.add(u[i])
        

        u = counter.get_dict()
        ans = 0
        for i in range(K):
            if not i in u: continue
            c = u[i]
            ans += c*(c-1)//2
        

        print(ans)
            

    # ... 