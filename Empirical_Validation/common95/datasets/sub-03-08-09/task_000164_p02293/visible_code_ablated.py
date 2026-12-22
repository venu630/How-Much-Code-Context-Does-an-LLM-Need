from collections import defaultdict,deque
import sys,heapq,bisect,math,itertools,string,queue
sys.setrecursionlimit()
INF = float('inf')
mod = 10**9+7
eps = 10**-7
return int(input())
return list(map(int, input().split()))
return list(input().split())

    if a < -eps: return -1
    if a >  eps: return  1
    return 0

          
          
        pass

        return [self.x,self.y]

        return Point(self.x+p.x, self.y+p.y)
        return self + p

        return Point(self.x - p.x, self.y - p.y)
        return self - p

        return Point(self.x/n, self.y/n)
        return self / n

        return Point(self.x*n, self.y*n)
        return self * n

            
        if tmp != 0:
            return tmp < 0
        else:
            return sgn(self.y - other.y) < 0

        return sgn(self.x - other.x) == 0 and sgn(self.y - other.y) == 0

        return math.sqrt(self.x**2+self.y**2)

        return self.x * p.x + self.y*p.y

        return self.x * p.y - self.y*p.x

        return math.atan2(y,x)

      
    if tmp > 0:   return 1   
    elif tmp < 0: return -1  
    else: 
        if sgn((b-a).dot(c-a)) < 0: return -2 
        if sgn((a-b).dot(c-b)) < 0: return  2 
        return 0 

    if sgn((b-a).det(c-d)) != 0: return 1 
    else:
        if sgn((b-a).det(c-a)) != 0: return 0 
        else: return -1 

    return sgn(iSP(a,b,c)*iSP(a,b,d))<=0 and sgn(iSP(c,d,a)*iSP(c,d,b)) <= 0

      
      
    return a+(tmp1/tmp2)

    return abs(((c-a).det(b-a))/((b-a).abs()))

    if sgn((b-a).dot(c-a)) < 0: 
        return (c-a).abs()
    if sgn((a-b).dot(c-b)) < 0: 
        return (c-b).abs()
    return DistanceLineToPoint(a,b,c)

        
    return Intersection(a,b,c,d)

      
      
      
    for i in range(L):
          
          
    return S

      
      
      
      
    for i in range(L):
          
          
          
    return G/S

    Plist.sort()
      
      
      
    for p in Plist:
        while quL >= 2 and iSP(qu[quL-2],qu[quL-1],p) == 1:
            qu.pop()
              
        qu.append(p)
          

      
      
    for p in Plist:
        while qdL >= 2 and iSP(qd[qdL-2],qd[qdL-1],p) == -1:
            qd.pop()
              
        qd.append(p)
          

    qd.pop()
    qu.popleft()
         
    return hidari

N = int(input())
[MASK]