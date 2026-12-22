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
    e=LI()
    d=defaultdict(int)
    for i in e:
        d[i]+=1
    for i in d.values():
        if i != 2:
            print("no")
            
    else:
        print("yes")
    
def B():
    n=I()
    a=LI()
    a.sort()
    ans=-float("inf")
    [MASK]
    print(ans)
    
def C():
    
def D():
    
def E():
    
def F():
    
def G():
    
def H():
    
def I_():
    
def J():
    
if __name__ == "__main__":
    B()