sys.setrecursionlimit(100000)
def read_int():
     input()
def read_int_n():
     input()
def read_float():
     input()
def read_float_n():
     input()
def read_str():
     input()
def read_str_n():
     input()
def error_print(*args):
    print(*args, file=sys.stderr)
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
    print(slv(N, M, S))
if __name__ == '__main__':
    main()