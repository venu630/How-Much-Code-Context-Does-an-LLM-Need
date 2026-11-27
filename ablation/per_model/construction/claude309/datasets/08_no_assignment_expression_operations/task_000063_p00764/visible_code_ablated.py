import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit()
inf = 10**20
eps = 1.0 / 10**13
mod = 10**9+7
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

def LI(): return [int(x) for x in sys.stdin.readline().split()]
def LI_(): return [int(x)-1 for x in sys.stdin.readline().split()]
def LF(): return [float(x) for x in sys.stdin.readline().split()]
def LS(): return sys.stdin.readline().split()
def I(): return int(sys.stdin.readline())
def F(): return float(sys.stdin.readline())
def S(): return input()
def pf(s): return print(s, flush=True)

def _kosa(a1, a2, b1, b2):
      
      
      
      

      
      
    return tc*td < 0

def kosa(a1, a2, b1, b2):
    return _kosa(a1,a2,b1,b2) and _kosa(b1,b2,a1,a2)

def distance(x1, y1, x2, y2):
    return math.sqrt((x1-x2)**2 + (y1-y2)**2)

def distance_p(a, b):
    return distance(a[0], a[1], b[0], b[1])

def polar(a, r):
    return (math.cos(r) * a, math.sin(r) * a)

def intersection_c(ap, bp):
      
      
      
    if d > ar + br or d < abs(ar - br):
        return None

                
           
         
         
    return [(ax+r1[0], ay+r1[1]), (ax+r2[0], ay+r2[1])]

def main():
      

    def f(n):
              
          
        for i in range(n-1):
            inters.append(intersection_c(a[i], a[]))
              
          
          
          
        for k in range(n-1):
            if not kosa(s,rt,inters[k][0],inters[k][1]):
                  
                break
        if rf:
            return distance_p(s,rt)

        [MASK]

          
        # print('dp', dp)
        for i in range(n-1):
            for j in range(2):
                  
                  
                for k in range(i+1,n-1):
                    for l in range(2):
                          
                          
                        for m in range(i+1,k):
                            if not kosa(s,t,inters[m][0], inters[m][1]):
                                  
                                break
                        # print('s,t,f',s,t,f)
                        if f:
                                
                            if dp[k][l] > nd:
                                  
                  
                  
                for k in range(i+1,n-1):
                    if not kosa(s,t,inters[k][0], inters[k][1]):
                          
                        break
                if f:
                        
                    if r > nd:
                          
            # print('i',i,inters[i])
            # print('dp', dp)
            # print('r', r)
        return '{:0.5f}'.format(r)

    while 1:
          
        if n == 0:
            break
        rr.append(f(n))

    return '\n'.join(map(str,rr))


print(main())