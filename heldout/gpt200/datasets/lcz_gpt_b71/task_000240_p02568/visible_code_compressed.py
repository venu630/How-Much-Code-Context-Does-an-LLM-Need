import sys
readline = sys.stdin.readline


class Lazysegtree:


    def __init__(self, A, fx, ex, fm, initialize = True):
        #作用の単位元をNoneにしている
        #fa(operator, idx)の形にしている、data[idx]の長さに依存する場合などのため
        self.N = len(A)
        self.N0 = 2**(self.N-1).bit_length()
        self.ex = ex
        self.fx = fx
        self.fm = fm
        self.lazy = [None]*(2*self.N0)
        if initialize:
            self.data = [self.ex]*self.N0 + A + [self.ex]*(self.N0 - self.N)
            for i in range(self.N0-1, -1, -1):
                self.data[i] = self.fx(self.data[2*i], self.data[2*i+1]) 
        else:
            self.data = [self.ex]*(2*self.N0)

# ... 






    
    def operate(self, l, r, x):
        L = l+self.N0
        R = r+self.N0
 

    # ... 

        [MASK]
        

    # ... 



def fm(o, p):

    return (o[0]*p[0], o[0]*p[1] + o[1])
    
 

N, Q = map(int, readline().split())
A = list(map(int, readline().split()))
 

    # ... 

print('\n'.join(map(str, Ans)))