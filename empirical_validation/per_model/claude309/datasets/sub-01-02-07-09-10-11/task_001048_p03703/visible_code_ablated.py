sys.setrecursionlimit(10**7)
def input():
     sys.stdin.readline()
def I():  input()
def LI():  input()
def LIR(row,col):
    if row <= 0:
            
    elif col == 1:
            
    else:
        read_all= [LI()for _ in range(row)]
         
def compress(A,reduction=True,start=0):
    [MASK]
class BIT:
    """
    a[1]~a[n]の数列を想定
    """
    def __init__(self,n):
        self.size=n
        self.tree= [0]*(n+1)
    def add(self,index,x):
        """
        a[index]にxを加算
        """
        while index <= self.size:
            self.tree[index]+=x
            index+=index& (-index)
    def sum(self,index):
        """
        a[1]~a[index]の和
        """
        s=0
        while index:
            s+=self.tree[index]
            index-=index& (-index)
         
    def search(self,value):
        """
        sum(index) >= value を満たす最小のindex
        sum(n) < value のとき n+1 を返す
        """
        i=0
        s=0
        step=1<< (self.size.bit_length()-1)
        while step:
            if i+step <= self.size and s + self.tree[i+step] < value:
                i+=step
                s+=self.tree[i]
            step>>=1
         
for i in range(N):
    ca.append(ca[-1]+a[i])
for i in range(N+1):
    ans+=bit.sum(A[i])
    bit.add(A[i],1)
print(ans)