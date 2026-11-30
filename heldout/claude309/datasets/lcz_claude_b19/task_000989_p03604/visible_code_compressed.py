import sys
input = sys.stdin.readline
 

MOD = 10**9 + 7
 

N = int(input())
ball = [tuple(int(x) for x in input().split()) for _ in range(N+N)]
 
U = N+N+10
fact = [1] * (U+1); fact_inv = [1] * (U+1)
for n in range(1,U+1):
    fact[n] = fact[n-1] * n % MOD
fact_inv[U] = pow(fact[U],MOD-2,MOD)
for n in range(U,0,-1):
    fact_inv[n-1] = fact_inv[n] * n % MOD
 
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
    V = set()

    V_x = set()
    V_y = set()
    q = [(x,y)]
    [MASK]

    # ... 


 
def make_get_patterns(V_x,V_y):

    # ... 


 
def F(V,V_x,V_y):
    # 連結成分上の順序がうまくいっている確率を返す
    if len(V) != len(V_x) + len(V_y):
        return 0
    V = sorted(V)
    ret = 0
    for get in make_get_patterns(V_x,V_y):
        den = 1
        dp_x = {x:0 for x in V_x}
        dp_y = {y:0 for y in V_y}
        for x,y in V:
            if get[(x,y)] == 0: # x軸でとる
                k = dp_x[x] + 1
            else:
                k = dp_y[y] + 1
            dp_x[x] += k
            dp_y[y] += k
            den *= k
            den %= MOD

        # ... 

    prob *= F(*c)
    prob %= MOD
    if prob == 0:
        break
answer = prob * fact[N+N] % MOD

print(answer)