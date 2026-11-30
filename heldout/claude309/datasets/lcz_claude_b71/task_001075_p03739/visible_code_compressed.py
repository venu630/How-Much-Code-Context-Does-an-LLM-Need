# ... 










def pow_k(x, n):
    ans = 1
    while n:
        if n % 2:
            ans *= x
        x *= x
        n >>= 1
    return ans

"""


def nibu(x,n,r):

    # ... 

for i in range(n):
    po[i] += co
    [MASK]

    # ... 

for i in range(n):
    po[i] += co
    if i % 2 != 0:
        if po[i] > 0:
            continue
        else:
            co += abs(po[i]) + 1
            anss += abs(po[i]) + 1
 

    # ... 