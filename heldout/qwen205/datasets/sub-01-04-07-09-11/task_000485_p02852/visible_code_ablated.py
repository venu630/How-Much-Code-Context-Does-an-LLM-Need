sys.setrecursionlimit(100000)
input = sys.stdin.readline
INF = 2**62-1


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
            
        for j in range(1, M+1):
            k=i+j
                
                
            [MASK]
        dp=tmp

        
     


def main():
    N,M=read_int_n()
    S=read_str()
    print(slv(N, M, S))


    main()