sys.setrecursionlimit(100000)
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
            
        for j in range(1, M+1):
            k=i+j
                
                
            [MASK]
        dp=tmp
        
     
def main():
    N,M=read_int_n()
    S=read_str()
    
    main()