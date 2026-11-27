sys.setrecursionlimit(10**8)
INF = float('inf')
mod = 10**9+7
eps = 10**-7
def inp():  input()
def inpl():  input()
def inpl_str():  input()

def sgn(a):
    if a < -eps: 
    if a >  eps:  
     

class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        pass

    def tolist(self):
         

    def __add__(self,p):
         
    def __iadd__(self,p):
         

    def __sub__(self,p):
         
    def __isub__(self,p):
         

    def __truediv__(self,n):
         
    def __itruediv__(self,n):
         

    def __mul__(self,n):
         
    def __imul__(self,n):
         

    def __lt__(self,other):
        tmp=sgn(self.x-other.x)
        if tmp != 0:
             
        else:
             

    def __eq__(self,other):
          

    def abs(self):
         

    def dot(self,p):
         

    def det(self,p):
         

    def arg(self,p):
         

def iSP(a,b,c):
    tmp=sgn((b-a).det(c-a))
    if tmp > 0:    
    elif tmp < 0: 
    else: 
        if sgn((b-a).dot(c-a)) < 0: 
        if sgn((a-b).dot(c-b)) < 0:  
         

def isToleranceLine(a,b,c,d):
    if sgn((b-a).det(c-d)) != 0:  
    else:
        if sgn((b-a).det(c-a)) != 0:  
        else: 

def isToleranceSegline(a,b,c,d):
      

def Intersection(a,b,c,d):
    tmp1= (b-a)*((c-a).det(d-c))
    tmp2= (b-a).det(d-c)
     

def DistanceLineToPoint(a,b,c):
     

def DistanceSeglineToPoint(a,b,c):
    if sgn((b-a).dot(c-a)) < 0: 
         
    if sgn((a-b).dot(c-b)) < 0: 
         
     

def Vfoot(a,b,c):
    d=c+Point((b-a).y,-(b-a).x)
     

def PolygonArea(Plist):
    Plist=ConvexHull(Plist)
    L=len(Plist)
    S=0
    for i in range(L):
        tmpS= (Plist[i-1].det(Plist[i]))/2
        S+=tmpS
     

def PolygonG(Plist):
    Plist=ConvexHull(Plist)
    L=len(Plist)
    S=0
    G=Point(0,0)
    for i in range(L):
        tmpS= (Plist[i-1].det(Plist[i]))/2
        S+=tmpS
        G+= (Plist[i-1]+Plist[i])/3*tmpS
     

def ConvexHull(Plist):
    Plist.sort()
    L=len(Plist)
    qu=deque([])
    quL=0
    for p in Plist:
        while quL >= 2 and iSP(qu[quL-2],qu[quL-1],p) == 1:
            qu.pop()
            quL-=1
        qu.append(p)
        quL+=1

    qd=deque([])
    qdL=0
    for p in Plist:
        while qdL >= 2 and iSP(qd[qdL-2],qd[qdL-1],p) == -1:
            qd.pop()
            qdL-=1
        qd.append(p)
        qdL+=1

    qd.pop()
    qu.popleft()
    hidari=list(qd)+list(reversed(qu))
     

N=int(input())
[MASK]