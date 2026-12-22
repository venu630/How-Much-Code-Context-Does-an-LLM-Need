sys.setrecursionlimit(100000)
input = sys.stdin.readline
INF = 2**62-1
def read_int():
     
def read_int_n():
     
def read_float():
     
def read_float_n():
     
def read_str():
     
def read_str_n():
     
def error_print(*args):
    
def mt(f):
    def wrap(*args, **kwargs):
        s=time.time()
        ret=f(*args,**kwargs)
        e=time.time()
        error_print(e-s,'sec')
         
     
@mt
def slv(N, M, S):
    def init():
             
    dp=init()
    dp[0]= [0, []]
    for i in range(N):
        tmp=deepcopy(dp)
        if S[i] == '1':
            
        for j in range(1, M+1):
            k=i+j
            if k > N:
                
            if S[k] == '1':
                
            [MASK]
        dp=tmp
    if dp[N][0] == INF:
        
     
def main():
    N,M=read_int_n()
    S=read_str()
    
if __name__ == '__main__':
    main()