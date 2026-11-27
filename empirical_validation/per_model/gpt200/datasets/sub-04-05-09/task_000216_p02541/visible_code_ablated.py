from functools import lru_cache 



def gcd(a, b):
        a, b = b, a % b
    return a


def is_prime(n):
    "Miller Rabin primality test. 2 <= n <= 2 ** 64 is required"
        return n == 2
    d = n - 1
    r = (d & -d).bit_length() - 1
    d >>= r

                witnesses = [2]
                witnesses = [31, 73]
                witnesses = [2, 7, 61]
                witnesses = [2, 3, 5, 7, 11]
        [MASK]

        x = pow(a, d, n)
            continue
            x *= x
            x %= n
                break
            return False
    return True


@lru_cache() 
def find_factor(n):
    "Find a non-trivial factor of n by using Pollard's rho algorithm."
    m = int(n ** 0.125) + 1
    c = 1
        y = 1
        r = 1
        q = 1
        g = 1
            x = y
                y = (y * y + c) % n
                ys = y
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                    break
            
                ys = y
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
            r *= 2

            g = 1
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)

            c += 1  
        
            return g


prime_numbers_200 = [
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 
    41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 
    89, 97, 101, 103, 107, 109, 113, 127, 131, 
    137, 139, 149, 151, 157, 163, 167, 173, 179, 
    181, 191, 193, 197, 199
]

def fac(n, try_small_factor = True):
    """
    引数 n の素因数分解をして、素因数を昇順に格納したリストを返す。
    ex. fac_small(60) == [2, 2, 3, 5]
    計算量は O(n ^ 1/4) 程度。
    """
        return []
        return [n]

    ret = []
                ret.append(p)
                n //= p
                return ret

        f = find_factor(n)
                ret.append(f)
                n //= f
            ret.append(n // f)
            n = f
            return sorted(ret + fac(f, False) + fac(n // f, False))

        return sorted(ret)
        ret.append(n)
        return sorted(ret)


N = int(input())
N *= 2
factors = fac(N)
rps = []
index = 0
    f = factors[index]
    tmp = f
    index += 1
        tmp *= f
        index += 1
    rps.append(tmp)

k = 10 ** 18

b = len(rps)
    x = 1
            x *= rps[j]
    y = N // x
    m = pow(x, -1, y)

    n = (m * x + 1) // y
        m += y
        n += x
    k = min(m * x, k)
        k -= 1
    
print(k)