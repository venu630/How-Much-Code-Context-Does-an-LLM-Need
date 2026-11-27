import math
import fractions

def make_divisors(n):
    divisors = []
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append(n//i)

    # divisors.sort()
    return divisors

def ValueToBits(x,digit):
    res = [0 for i in range(digit)]
    now = x
    for i in range(digit):
        res[i]=now%2
        now = now >> 1
    return res

def BitsToValue(arr):
    n = len(arr)
    ans = 0
    for i in range(n):
        ans+= arr[i] * 2**i
    return ans

def ValueToArray10(x, digit):
    ans = [0 for i in range(digit)]
    now = x
    for i in range(digit):
        ans[digit-i-1] = now%10
        now = now //10
    return ans

'''
def cmb(n, r, p):
    if (r < 0) or (n < r):
        return 0
    r = min(r, n - r)
    return fact[n] * factinv[r] * factinv[n-r] % p

p = 10 ** 9 + 7
N = 10 ** 6 + 2
fact = [1, 1]  # fact[n] = (n! mod p)
factinv = [1, 1]  # factinv[n] = ((n!)^(-1) mod p)
inv = [0, 1]  # factinv 計算用

for i in range(2, N + 1):
    fact.append((fact[-1] * i) % p)
    inv.append((-inv[p % i] * (p // i)) % p)
    factinv.append((factinv[-1] * inv[-1]) % p)
'''


#a = list(map(int, input().split()))

n = int(input())

for k in range(n):
        
    a = list(map(int, input().split()))
    ac = []
    for j in range(4):
        a[j] -= 1
        ac.append(a[j])
    
    t = [[0 for i in range(30)] for j in range(4)]
         
    for j in range(4):
        for i in range(30):
            t[j][i] = a[j]%3
            a[j] = a[j]//3
    
    cor1 = -1
    
    for i in range(30):
        if(t[0][29-i] != t[2][29-i]):
            cor1 = -1
            break
        else:
            if(t[0][29-i] == 1):
                cor1 = 29-i
                break
    cor2 = -1
    for i in range(30):
        if(t[1][29-i] != t[3][29-i]):
            cor2 = -1
            break
        else:
            if(t[1][29-i] == 1):
                cor2 = 29-i
                break
    
    
    
    if(cor1>=cor2 and cor1>=0):
        base = 3**cor1
        x1 = ac[0]%base
        x2 = ac[2]%base
        xdist = min(base+1-x1 + base+1-x2, x1+1 + x2+1)
        ydist = abs(ac[1]-ac[3])
        #print(xdist,ydist)
        print(int(0.01+xdist+ydist))
        
    elif(cor2>=cor1 and cor2>=0):
        base = 3**cor2
        y1 = ac[1]%base
        y2 = ac[3]%base
        ydist = min(base+1-y1 + base+1-y2, y1+1 + y2+1)
        xdist = abs(ac[0]-ac[2])
        print(int(0.01+xdist+ydist))
    else:
        dist = 0
        r1, c1, r2, c2 = ac[0], ac[1], ac[2], ac[3]
        for level in range(29, -1, -1):
            block_size = 3**level
            block_r1 = r1 // block_size
            block_c1 = c1 // block_size
            block_r2 = r2 // block_size
            block_c2 = c2 // block_size

            if block_r1 != block_r2 or block_c1 != block_c2:















                print(abs(ac[0]-ac[2]) + abs(ac[1]-ac[3]))
                break
        else:
            print(abs(ac[0]-ac[2]) + abs(ac[1]-ac[3]))





















