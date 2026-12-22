sys.setrecursionlimit(10**5)
def LI():  stdin.readline()
def LF():  stdin.readline()
def LI_():   stdin.readline()
def II():  stdin.readline()
def IF():  stdin.readline()
def LS():  stdin.readline()
def S():  stdin.readline()
def IR(n):     
def LIR(n):     
def FR(n):     
def LFR(n):     
def LIR_(n):     
def SR(n):     
def LSR(n):     
def A():
    
def B():
    
def C():
    d,g=LI()
    pc=LIR(d)
    ans=float("INF")
    tokumono=list(itertools.product((0,1),repeat=d))
    for toku in tokumono:
        ansa=0
        ansb=0
        for i in range(len(toku)):
            if toku[i] == 1:
                ansa+=pc[i][0]
                ansb+=pc[i][0]* (i+1)*100+pc[i][1]
        for k in range(len(toku) - 1, -1, -1):
            [MASK]
    print(ans)
    
def D():
    N,X=LI()
    def dfs(n, x):
        if x == 1 and n > 0:
             
        elif x < 2 ** (n + 1) - 1:
             
        elif x == 2 ** (n + 1) - 1:
             
        elif x == 2 ** (n + 2) - 3:
              
        else:
              
    a=dfs(N,X)
    print(a)
    
def E():
    
def F():
    
def G():
    
def H():
    
if __name__ == '__main__':
    C()