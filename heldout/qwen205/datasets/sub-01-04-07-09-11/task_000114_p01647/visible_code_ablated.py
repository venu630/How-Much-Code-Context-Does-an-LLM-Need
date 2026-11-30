readline = sys.stdin.readline
write = sys.stdout.write
cs = "XX23456789TJQKA"
ss = "SHDC"
def conv(s):
     
c_mp = {}
for i in range(9):
    es= []
    for j in range(5):
        es.append(((i+j)%13)+2)
    xs=tuple(sorted(es))
    c_mp[xs]=es[-1]
c_mp[2, 3, 4, 5, 14] = 5

def calc(p):
    xs= [b for a,b in p]
    xs.sort()
    key=tuple(xs)
    mp= {}
    for x in xs:
        mp[x]=mp.get(x,0)+1
    ys=sorted(mp.items(),key=lambda x: (x[1],x[0]),reverse=True)
    m=p[0][0]
    s= (all(a==m for a,b in p))
         
         
        p,q=ys
          
        p,q=ys
          
         
         
        p,q0,q1=ys
          
        p0,p1,q=ys
          
        p,q0,q1,q2=ys
          
     

def select(C):
    k=None
    for p in combinations(C, r = 5):
        r=calc(p)
            k=r
     

def check(A, B, C):
    PA=select(A+C)
    PB=select(B+C)
     

def solve():
    s=readline().strip()
         
    *A,=map(conv,s.split())
    *B,=map(conv,readline().split())
    *C,=map(conv,readline().split())
    E= [[1]*15for i in range(4)]
    for p, q in A + B + C:
        E[p][q]=0
    cnt=su=0
    for i0 in range(4):
        [MASK]
    write("%.16f\n" % (cnt / su))
     
while solve():
    ...