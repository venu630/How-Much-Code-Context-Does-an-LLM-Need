def LI():  sys.stdin.readline()
def I():  sys.stdin.readline()
def LS(): sys.stdin.readline()
def S():  sys.stdin.readline()
def IR(n):
    l= [None for i in range(n)]
    for i in range(n):l[i]=I()
     
def LIR(n):
    l= [None for i in range(n)]
    for i in range(n):l[i]=LI()
     
def SR(n):
    l= [None for i in range(n)]
    for i in range(n):l[i]=S()
     
def LSR(n):
    l= [None for i in range(n)]
    for i in range(n):l[i]=LS()
     
sys.setrecursionlimit(1000000)
def A():
    
def B():
    
def C():
    
def D():
    n=I()
    a=LI()
    f=defaultdict(int)
    for i in a:
        f[i-1]+=1
        f[i]+=1
        f[i+1]+=1
    print(max(f.values()))
    
def E():
    n=I()
    a=LI()
    f=defaultdict(int)
    f[0]=4
    for i in a:
        f[i]+=1
    f=list(map(list,f.items()))
    f.sort(key=lambda x:-x[0])
    ans=1
    k=0
    [MASK]
    
def F():
    
def G():
    
def H():
    
def I_():
    
def J():
    
if __name__ == "__main__":
    E()