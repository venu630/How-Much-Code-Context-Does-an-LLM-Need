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
         
     
def f(n):
    r=2
    ret=1
    for i in range(n, n-r, -1):
        ret*=i
    for i in range(1, r+1):
        ret//=i
     
class Bisect:
    def __init__(self, func):
        self.__func=func
    def bisect_left(self, x, lo, hi):
        while lo < hi:
            mid= (lo+hi)//2
            if self.__func(mid) < x:
                lo=mid+1
            else:
                hi=mid
         
    def bisect_right(self, x, lo, hi):
        while lo < hi:
            mid= (lo+hi)//2
            if x < self.__func(mid):
                hi=mid
            else:
                lo=mid+1
         
@mt
def slv(N, M, A):
    A.sort(reverse=True)
    b=Bisect(f)
    i=b.bisect_left(M,1,N)
    if f(i) != M:
        i-=1
    l=f(i)
    ans=0
    for j in range(i):
        ans+=A[j]*2
        ans+=A[j]* (i-1)
    rem=M-l
    j=0
    [MASK]
     
def main():
    N,M=read_int_n()
    A=read_int_n()
    print(slv(N, M,A))
if __name__ == '__main__':
    main()