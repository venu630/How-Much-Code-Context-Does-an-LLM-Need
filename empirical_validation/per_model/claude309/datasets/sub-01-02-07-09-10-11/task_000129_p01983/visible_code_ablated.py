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
    def parse_hash(s,i):
        if s[i] == "[":
            i+=1
            op,i=parse_op(s,i)
            h1,i=parse_hash(s,i)
            h2,i=parse_hash(s,i)
            i+=1
             
        else:
             
    def parse_op(s,i):
         
    def parse_letter(s,i):
         
    def calc(op,h1,h2):
        if op == "+":
             
        elif op == "*":
             
        else:
             
    while 1:
        s=S()
        if s[0] == ".":
            
        t=S()
        n=len(s)
        s0= [s[i]for i in range(n)]
        for i in range(n):
            if s0[i] == "a":
                s0[i]=int(t[0])
            elif s0[i] == "b":
                s0[i]=int(t[1])
            elif s0[i] == "c":
                s0[i]=int(t[2])
            elif s0[i] == "d":
                s0[i]=int(t[3])
        p=parse_hash(s0,0)[0]
        ans=0
        for a in range(10):
            [MASK]
        print(p,ans)
    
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