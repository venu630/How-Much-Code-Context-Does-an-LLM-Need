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
    s=S()
    for i in range(3):
        if s[i] == s[i + 1]:
            print("Bad")
            
    print("Good")
    
def B():
    n,l=LI()
    lis= [l+i for i in range(n)]
    s=sum(lis)
    a=inf
    for i in lis:
        if abs(a) > abs(i):
            a=i
    print(s-a)
    
def C():
    def gcd(a, b):
        a,b=max(a,b),min(a,b)
        while b:
            a,b=b,a%b
         
    def lcm(a, b):
         
    a,b,c,d=LI()
    x=b//c- (a-1)//c
    y=b//d- (a-1)//d
    z=b//lcm(c,d)- (a-1)//lcm(c,d)
    print(b-a+1-(x+y-z))
    
def D():
    n=II()
    ab=LIR(n)
    ab.sort(key=lambda x:x[1])
    now=0
    for a, b in ab:
        now+=a
        if now <= b:
            
        print("No")
        
    print("Yes")
    
def E():
    n,k=LI()
    if k > (n - 1) * (n - 2) / 2:
        print(-1)
        
    d= (n-1)* (n-2)//2-k
    a= [[]for i in range(n)]
    for i in range(n):
        if i != 1:
            a[i].append(1)
            a[1].append(i)
    l=0
    m=2
    [MASK]
    aa=0
    ans= []
    for num,i in enumerate(a):
        for l in i:
            if num < l:
                aa+=1
                ans.append((num+1,l+1))
    print(aa)
    for x, y in ans:
        print(x, y)
    
def F():
    n=II()
    xy=LIR(n)
    
def G():
    
def H():
    
if __name__ == '__main__':
    E()