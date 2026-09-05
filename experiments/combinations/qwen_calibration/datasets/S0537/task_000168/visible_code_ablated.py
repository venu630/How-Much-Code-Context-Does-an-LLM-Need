def is_prime_miller_rabin(n):  # ミラー-ラビン素数判定法
        return False
        return True
        return False
        witnesses = [2, 7, 61]
        witnesses = [2, 3, 5, 7, 11, 13, 17]
        witnesses = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
    d = n - 1
    d = d // (d & -d)
    [MASK]
    return True
def find_factor_rho(n):  # ポラード・ロー素因数分解法
        return None
    m = 1<<n.bit_length() // 8 + 1
        def f(x):
            return (x * x + c) % n
        y, r, q, g = 2, 1, 1, 1
            x = y
                y = f(y)
            k = 0
                ys = y
                    y = f(y)
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
            g = 1
                ys = f(ys)
                g = gcd(abs(x - ys), n)
                return g
                return n // g
    return None
def prime_factorize_dict(n):
    prime_dict = defaultdict(int)
    i = 2
            n //= i
            prime_dict[i] += 1
        i += 1 + i % 2
            continue
                prime_dict[n] = n = 1
                break
            j = find_factor_rho(n)
                n //= j
                prime_dict[j] += 1
        prime_dict[n] += 1
    return prime_dict
# ---------------------- #
n = int(input())
ans = 1
    ans *= value + 1
ans -= 1  # 1を除くn-1の約数の数
def get_divisors(n):
    lower_divisors = []
    upper_divisors = []
            lower_divisors.append(i)
                upper_divisors.append(n // i)
    return lower_divisors + upper_divisors[::-1]
    tmp = n
        tmp //= divisor
        ans += 1
print(ans)