# ... 



 

def is_prime(n):

    # ... 

    # witnesses をいい感じに決める。
    if n < 2152302898747:
        if n < 9080191:
            if n < 2047:
                witnesses = [2]
            else:
                witnesses = [31, 73]
        else:
            if n < 4759123141:
                witnesses = [2, 7, 61]
            else:
                witnesses = [2, 3, 5, 7, 11]
    else:
        [MASK]

    # witnesses の決定終了
 

    # ... 



 
def fac(n, try_small_factor = True):

    # ... 

    if n == 1:
        return sorted(ret)
    else:
        ret.append(n)
        return sorted(ret)
 


N = int(input())

N *= 2
factors = fac(N)
rps = []

    # ... 

b = len(rps)
for i in range(1 << b):
    x = 1
    for j in range(b):
        if i & (1 << j):
            x *= rps[j]
    y = N // x
    m = pow(x, -1, y)
 

    n = (m * x + 1) // y
    if m == 0 or n == 0:
        m += y
        n += x
    k = min(m * x, k)
    if k * (k - 1) % N == 0:
        k -= 1
    # print(x, y, m * x)
    

print(k)