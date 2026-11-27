mod = 10**9 + 7
from collections import deque

def main():
    N = iip(False)
    A = iip(True)

    result = [0] * (N+2)
    ans = []

    # We are given A[1..N] (0-indexed as A[0..N-1])
    # Let x[i] be 1 if we put a ball in box i, 0 otherwise (1-indexed)
    # Condition: For each i, sum_{j: i|j} x[j] ≡ A[i] (mod 2)
    # This is a system of linear equations mod 2.
    # Note: The system is lower triangular if we process from i=N down to 1.
    # Specifically, for i = N, N-1, ..., 1:
    #   x[i] = A[i] - sum_{j=2*i, 3*i, ... <= N} x[j] (mod 2)
    # But since we process from large i to small i, when computing x[i],
    # all x[j] for j > i are already known.
    
    # Let result[i] = x[i] (1-indexed)
    # We'll compute result[i] for i from N down to 1.
    
    # Note: A is 0-indexed, so A[i-1] corresponds to a_i.
    
    # Initialize result with zeros
    # We'll use result[1..N] (index 1 to N)
    
    # For i from N down to 1:
    #   s = sum_{k=2}^{floor(N/i)} result[k*i]  (mod 2)
    #   result[i] = (A[i-1] - s) % 2
    # But mod 2, subtraction is same as addition, so:
    #   result[i] = (A[i-1] - s) % 2 = (A[i-1] + s) % 2? 
    # Actually: we want s + result[i] ≡ A[i-1] (mod 2) => result[i] ≡ A[i-1] - s (mod 2)
    # Since mod 2, -s = s, so result[i] = (A[i-1] - s) % 2 = (A[i-1] + s) % 2? 
    # But note: in mod 2, subtraction and addition are the same.
    # So: result[i] = (A[i-1] - s) % 2 = (A[i-1] + s) % 2? 
    # Actually: (a - b) mod 2 = (a + b) mod 2 because -b ≡ b (mod 2).
    # However, let's be precise: 
    #   We have: s + result[i] ≡ A[i-1] (mod 2) 
    #   => result[i] ≡ A[i-1] - s (mod 2) 
    #   But in mod 2, subtraction is same as addition: result[i] = (A[i-1] + s) % 2? 
    #   Actually: if s=0, then result[i] = A[i-1]; if s=1, then result[i] = 1 - A[i-1] = A[i-1] + 1 (mod 2).
    #   So: result[i] = (A[i-1] - s) % 2 = (A[i-1] + s) % 2? 
    #   Because: 0-0=0, 0-1=-1≡1, 1-0=1, 1-1=0 -> same as XOR, which is same as addition mod 2.
    #   So yes: result[i] = (A[i-1] + s) % 2? 
    #   But wait: the equation is: s + result[i] = A[i-1] (mod 2) 
    #   => result[i] = A[i-1] - s (mod 2) = A[i-1] + s (mod 2) because -1 ≡ 1 mod 2.
    #   So: result[i] = (A[i-1] + s) % 2? 
    #   However, let me check with sample: 
    #       N=3, A = [1,0,0] (0-indexed: A[0]=1, A[1]=0, A[2]=0)
    #       i=3: s = 0 (since 2*3=6>3), so result[3] = (A[2] + 0) % 2 = 0.
    #       i=2: s = result[4] (but 4>3, so 0) -> result[2] = (A[1] + 0) % 2 = 0.
    #       i=1: s = result[2] + result[3] = 0+0 = 0 -> result[1] = (A[0] + 0) % 2 = 1.
    #       So we get [1,0,0] -> which is correct.
    #
    #   But wait: the condition for i=1: boxes 1,2,3 -> total balls = 1+0+0 = 1, which should equal a1=1 -> correct.
    #   So the formula: result[i] = (A[i-1] + s) % 2? 
    #   However, note: the equation is: s + result[i] ≡ A[i-1] (mod 2) 
    #   => result[i] ≡ A[i-1] - s (mod 2) 
    #   But in mod 2, subtraction is same as addition, so we can write:
    #        result[i] = (A[i-1] - s) % 2 
    #   However, in Python, negative mod: we can do (A[i-1] - s) % 2, but since A[i-1] and s are 0/1, 
    #   we can also do: result[i] = A[i-1] ^ s? 
    #   Actually: 
    #        if A[i-1]=0, s=0 -> 0
    #        A[i-1]=0, s=1 -> 1 (because 0-1 = -1 ≡ 1 mod2, and 0+1=1 mod2)
    #        A[i-1]=1, s=0 -> 1
    #        A[i-1]=1, s=1 -> 0
    #   So it's the same as XOR: result[i] = A[i-1] ^ s? 
    #   But wait: the equation is: s + result[i] = A[i-1] mod2 -> 
    #        result[i] = A[i-1] - s mod2 = A[i-1] + s mod2? 
    #   Actually, no: because 1+1=2≡0, and 0+0=0, 0+1=1, 1+0=1 -> so yes, it's the same as XOR.
    #   However, note: the equation is: s + result[i] = A[i-1] mod2 -> 
    #        result[i] = A[i-1] - s mod2 = A[i-1] + s mod2? 
    #   But in mod2, subtraction is same as addition, so we can use addition.
    #   So: result[i] = (A[i-1] + s) % 2? 
    #   However, in mod2, (a+b) mod2 = (a XOR b) only when we don't have carry, but for two bits it is the same.
    #   So we can do: result[i] = (A[i-1] + s) % 2, but since s is a sum mod2, we can compute s mod2 as we go.
    #
    #   However, note: s is the sum of result[j] for j=2*i, 3*i, ... (mod2). 
    #   So we can compute s as the XOR (or sum mod2) of those result[j].
    #
    #   Therefore, we do:
    #        s = 0
    #        for j in range(2*i, N+1, i):
    #            s = (s + result[j]) % 2
    #        result[i] = (A[i-1] - s) % 2   # but mod2, so we can do (A[i-1] + s) % 2? 
    #        Actually: we want (s + result[i]) % 2 = A[i-1] % 2 -> 
    #            result[i] = (A[i-1] - s) % 2 
    #        However, in mod2, subtraction is same as addition, so:
    #            result[i] = (A[i-1] + s) % 2   [because -s ≡ s mod2]
    #        But wait: (s + result[i]) % 2 = A[i-1] 
    #            => result[i] = (A[i-1] - s) % 2 
    #        However, in mod2, (a - b) mod2 = (a + b) mod2? 


    print(sum(result))

    #print(result)
    for i, res in enumerate(result):
        if res == 1:
            ans.append(i)
    split_print_space(ans)


#####################################################ライブラリ集ここから

def split_print_space(s):
    print(" ".join([str(i) for i in s]))

def split_print_enter(s):
    print("\n".join([str(i) for i in s]))


def searchsorted(sorted_list, n, side):
    if side not in ["right", "left"]:
        raise Exception("sideはrightかleftで指定してください")

    l = 0
    r = len(sorted_list)

    if n > sorted_list[-1]:
        #print(sorted_list)
        return len(sorted_list)
    if n < sorted_list[0]:
        return 0

    while r-l > 1:
        x = (l+r)//2
        if sorted_list[x] > n:
            r = x
        elif sorted_list[x] < n:
            l = x
        else:
            if side == "left":
                r = x
            elif side == "right":
                l = x

    if side == "left":
        if sorted_list[l] == n:
            return r - 1
        else:
            return r

    if side == "right":
        if sorted_list[l] == n:
            return l + 1
        else:
            return l


def iip(listed):
    ret = [int(i) for i in input().split()]
    if len(ret) == 1 and not listed:
        return ret[0]
    return ret

def soinsuu_bunkai(n):
    ret = []
    for i in range(2, int(n**0.5)+1):
        while n % i == 0:
            n //= i
            ret.append(i)
        if i > n:
            break
    if n != 1:
        ret.append(n)
    return ret


def conbination(n, r, mod, test=False):
    if n <=0:
        return 0
    if r == 0:
        return 1
    if r < 0:
        return 0
    if r == 1:
        return n
    ret = 1
    for i in range(n-r+1, n+1):
        ret *= i
        ret = ret % mod

    bunbo = 1
    for i in range(1, r+1):
        bunbo *= i
        bunbo = bunbo % mod

    ret = (ret * inv(bunbo, mod)) % mod
    if test:
        #print(f"{n}C{r} = {ret}")
        pass
    return ret


def inv(n, mod):
    return power(n, mod-2)

def power(n, p):
    if p == 0:
        return 1
    if p % 2 == 0:
        return (power(n, p//2) ** 2) % mod
    if p % 2 == 1:
        return (n * power(n, p-1)) % mod


if __name__ == "__main__":
    main()
