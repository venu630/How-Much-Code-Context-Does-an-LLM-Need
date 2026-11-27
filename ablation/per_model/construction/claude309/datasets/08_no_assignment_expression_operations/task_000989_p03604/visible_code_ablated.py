import sys
input = sys.stdin.readline

MOD = 10**9 + 7

N = int(input())
ball = [tuple(int(x) for x in input().split()) for _ in range(N+N)]

U = N+N+10
fact = [1] * (U+1); fact_inv = [1] * (U+1)
for n in range(1,U+1):
          
fact_inv[U] = pow(fact[U],MOD-2,MOD)
for n in range(U,0,-1):
          

X_to_Y = [[] for _ in range(N+1)]
Y_to_X = [[] for _ in range(N+1)]
for x,y in ball:
    X_to_Y[x].append(y)
    Y_to_X[y].append(x)

# とりあえず連結成分に分けよう
visited_x = set()
visited_y = set()
components = []
for x,y in ball:
    if x in visited_x:
        continue
      
      
      
      
    [MASK]
      
      
    components.append((V,V_x,V_y))

def make_get_patterns(V_x,V_y):
          
          
              
              
      
    while deg1_x or deg1_y:
        while deg1_x:
              
              
              ; se.remove(x)
            if len(se) == 1: deg1_y.add(y)
            elif len(se) == 0: deg1_y.remove(y)
              ;   
        while deg1_y:
              
              
              ; se.remove(y)
            if len(se) == 1: deg1_x.add(x)
            elif len(se) == 0: deg1_x.remove(x)
              ;   
    for x in V_x:
        if rest_xy[x]:
              
            break
      ;   
    rest_yx[y].remove(x); deg1_y.add(y)
    while deg1_x or deg1_y:
        while deg1_x:
              
              
              ; se.remove(x)
            if len(se) == 1: deg1_y.add(y)
            elif len(se) == 0: deg1_y.remove(y)
              ;   
        while deg1_y:
              
              
              ; se.remove(y)
            if len(se) == 1: deg1_x.add(x)
            elif len(se) == 0: deg1_x.discard(x)
              ;   
    return get

def F(V,V_x,V_y):
    # 連結成分上の順序がうまくいっている確率を返す
    if len(V) != len(V_x) + len(V_y):
        return 0
      
      
    for get in make_get_patterns(V_x,V_y):
          
              
              
        for x,y in V:
            if get[(x,y)] == 0: # x軸でとる
                    
            else:
                    
              
              
              
              
          
    return ret % MOD

prob = 1
for c in components:
      
      
    if prob == 0:
        break
answer = prob * fact[N+N] % MOD
print(answer)