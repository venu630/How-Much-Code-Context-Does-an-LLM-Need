from collections import defaultdict,deque
import sys,heapq,bisect,math,itertools,string,queue
sys.setrecursionlimit(10**8)
INF = float('inf')
mod = 10**9+7
eps = 10**-7
def inp():  input()
def inpl():   input()
def inpl_str():  input()

###########################
#          幾何
###########################
def sgn(a):
    if a < -eps:  
    if a >  eps:   
     

class Point:
    def __init__(self,x,y):
        self.x = x
        self.y = y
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
        tmp = sgn(self.x - other.x)
        if tmp != 0:
               
        else:
                 

    def __eq__(self,other):
                   

    def abs(self):
         

    def dot(self,p):
             

    def det(self,p):
             

    def arg(self,p):
         

# 点の進行方向 a -> b -> c
def iSP(a,b,c):
    tmp = sgn((b-a).det(c-a))
    if tmp > 0:       # 左に曲がる場合
    elif tmp < 0:    # 右に曲がる場合
    else: # まっすぐ
        if sgn((b-a).dot(c-a)) < 0:   # c-a-b の順
        if sgn((a-b).dot(c-b)) < 0:    # a-b-c の順
          # a-c-bの順

# ab,cd の直線交差
def isToleranceLine(a,b,c,d):
    if sgn((b-a).det(c-d)) != 0:   # 交差する
    else:
        if sgn((b-a).det(c-a)) != 0:   # 平行
        else:   # 同一直線

# ab,cd の線分交差 重複，端点での交差もTrue
def isToleranceSegline(a,b,c,d):
         

# 直線ab と 直線cd の交点 (存在する前提)
def Intersection(a,b,c,d):
    tmp1 = (b-a)*((c-a).det(d-c))
    tmp2 = (b-a).det(d-c)
     

# 直線ab と 点c の距離
def DistanceLineToPoint(a,b,c):
     

# 線分ab と 点c の距離
def DistanceSeglineToPoint(a,b,c):
    if sgn((b-a).dot(c-a)) < 0: # <cab が鈍角
         
    if sgn((a-b).dot(c-b)) < 0: # <cba が鈍角
         
     

# 直線ab への 点c からの垂線の足
def Vfoot(a,b,c):
    d = c + Point((b-a).y,-(b-a).x)
     

# 多角形の面積
def PolygonArea(Plist):
    Plist = ConvexHull(Plist)
    L = len(Plist)
    S = 0
    for i in range(L):
        tmpS = (Plist[i-1].det(Plist[i]))/2
        S += tmpS
     

# 多角形の重心
def PolygonG(Plist):
    Plist = ConvexHull(Plist)
    L = len(Plist)
    S = 0
    G = Point(0,0)
    for i in range(L):
        tmpS = (Plist[i-1].det(Plist[i]))/2
        S += tmpS
        G += (Plist[i-1]+Plist[i])/3*tmpS
     

# 凸法
def ConvexHull(Plist):
    Plist.sort()
    L = len(Plist)
    qu = deque([])
    quL = 0
    for p in Plist:
        while quL >= 2 and iSP(qu[quL-2],qu[quL-1],p) == 1:
            qu.pop()
            quL -= 1
        qu.append(p)
        quL += 1

    qd = deque([])
    qdL = 0
    for p in Plist:
        while qdL >= 2 and iSP(qd[qdL-2],qd[qdL-1],p) == -1:
            qd.pop()
            qdL -= 1
        qd.append(p)
        qdL += 1

    qd.pop()
    qu.popleft()
    hidari = list(qd) + list(reversed(qu)) # 左端開始，左回りPlist
     

N = int(input())
[MASK]