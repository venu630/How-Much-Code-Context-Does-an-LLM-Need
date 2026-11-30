# ... 



 
def bitsum(a,bit): #ind 1～aまでの和を求める
 
    ret = 0
    x = a
    while x > 0:
        ret += bit[x]
        x -= x & (-1 * x)
    return ret
 
N = int(input())
 

    # ... 

LBIT = [0] * (2 * (10**5) + 10)
RBIT = [0] * (2 * (10**5) + 10)
 
[MASK]
 

ans = 0
now = 10**5+1
 
for i in range(N):
 

    # ... 

    if R_in_left >= L_in_right: #左にあるRに移動
 

    # ... 

        if nexp >= now:
            break
 

    # ... 

print (ans)