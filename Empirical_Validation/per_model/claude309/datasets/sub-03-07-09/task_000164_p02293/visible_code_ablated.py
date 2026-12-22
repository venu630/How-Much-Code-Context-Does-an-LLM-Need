from collections import defaultdict,deque
import sys,heapq,bisect,math,itertools,string,queue
sys.setrecursionlimit(10**8)
INF = float('inf')
mod = 10**9+7
eps = 10**-7
 input()
  input()
 input()

    if a < -eps:  
    if a >  eps:   
     

        self.x = x
        self.y = y
        pass

         

          
           

              
           

          
           

          
           

        tmp = sgn(self.x - other.x)
        if tmp != 0:
               
        else:
                 

                   

         

             

             

         

    tmp = sgn((b-a).det(c-a))
    if tmp > 0:       
    elif tmp < 0:    
    else: 
        if sgn((b-a).dot(c-a)) < 0:   
        if sgn((a-b).dot(c-b)) < 0:    
          

    if sgn((b-a).det(c-d)) != 0:   
    else:
        if sgn((b-a).det(c-a)) != 0:   
        else:   

         

    tmp1 = (b-a)*((c-a).det(d-c))
    tmp2 = (b-a).det(d-c)
     

     

    if sgn((b-a).dot(c-a)) < 0: 
         
    if sgn((a-b).dot(c-b)) < 0: 
         
     

    d = c + Point((b-a).y,-(b-a).x)
     

    Plist = ConvexHull(Plist)
    L = len(Plist)
    S = 0
    for i in range(L):
        tmpS = (Plist[i-1].det(Plist[i]))/2
        S += tmpS
     

    Plist = ConvexHull(Plist)
    L = len(Plist)
    S = 0
    G = Point(0,0)
    for i in range(L):
        tmpS = (Plist[i-1].det(Plist[i]))/2
        S += tmpS
        G += (Plist[i-1]+Plist[i])/3*tmpS
     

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
    hidari = list(qd) + list(reversed(qu)) 
     

N = int(input())
[MASK]