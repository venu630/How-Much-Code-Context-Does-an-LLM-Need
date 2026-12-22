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
mod = 1000000007

def A():
    s=input()
    c=I()
    a=eval(s)
    b=int(s[0])
    n=len(s)
    if n == 1:
        if int(s[0]) == c:
            print("U")
        else:
            print("I")
        quit()
    key=0if s[1]=="+"else 1
    for i in range(2,n):
        if not i%2:
            if key:
                b*=int(s[i])
            else:
                b+=int(s[i])
        else:
            key=0if s[i]=="+"else 1
    [MASK]
    

def B():
    

def C():
    

def D():
    

def E():
    

def F():
    

def G():
    

def H():
    

def I_():
    

def J():
    

if __name__ == "__main__":
    A()