class mymath:
    pi=3.14159265358979323846264338
    def pnum_eratosthenes(self, n):
        ptable= [0for i in range(n+1)]
        plist= []
        for i in range(2, n+1):
            if ptable[i]==0:
                plist.append(i)
                for j in range(i+i, n+1, i):
                    ptable[j]=1
         
    def pnum_check(self, n):
        if (n==1):
             
        elif (n==2):
             
        else:
            for x in range(2,n):
                if(n % x==0):
                     
             
    def gcd(self, a, b):
        if b == 0:
             
         
    def lcm(self, a, b):
         
    def mul(self, A, B):
        ans= []
        for a in A:
            c=0
            for j, row in enumerate(a):
                c+=row*B[j]
            ans.append(c)
         
    def is_integer(self, n):
        try:
            float(n)
        except ValueError:
             
        else:
             
    def dist(self, A, B):
        d=0
        for i in range(len(A)):
            d+= (A[i]-B[i])**2
        d=d**(1/2)
         
    def abs(self, n):
        if n >= 0:
             
        else:
            
class output:
    def list(self, l):
        l=list(l)
        for i, num in enumerate(l):
            print(num, end="")
            if i != len(l)-1:
                print(" ", end="")
        print()
def printA(A):
    N=len(A)
    for i, n in enumerate(A):
        print(n, end='')
        if i != N-1:
            print(' ', end='')
    print()
def get_input():
    N= []
    while True:
        try:
            N.append([int(x)for x in input().split(',')])
        except EOFError:
            
     
for d in D:
    ans="null"
    L= [0for x in range(13)]
    for i in d:
        L[i-1]+=1
    [MASK]
    print(ans)