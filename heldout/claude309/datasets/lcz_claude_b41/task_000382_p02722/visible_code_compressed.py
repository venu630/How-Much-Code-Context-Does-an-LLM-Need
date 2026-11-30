# ... 



def is_prime_miller_rabin(n):  # ミラー-ラビン素数判定法
    if n < 2:
        return False
    elif n in {2, 3, 5, 7, 11}:
        return True
    elif n % 2 == 0 or n % 3 == 0 or n % 5 == 0 or n % 7 == 0 or n % 11 == 0:
        return False

    if n < 4_759_123_141:
        witnesses = [2, 7, 61]
    elif n < 341_550_071_728_321:
        witnesses = [2, 3, 5, 7, 11, 13, 17]
    else:
        witnesses = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]

    d = n - 1
    d = d // (d & -d)

    [MASK]
    return True

# ... 



 
def prime_factorize_dict(n):

    # ... 

            while n % j == 0:
                n //= j
                prime_dict[j] += 1
    if n > 1:
        prime_dict[n] += 1
    return prime_dict
 

# ---------------------- #
 

n = int(input())
ans = 1
for value in prime_factorize_dict(n - 1).values():
    ans *= value + 1
ans -= 1  # 1を除くn-1の約数の数



def get_divisors(n):
    lower_divisors = []
    upper_divisors = []
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            lower_divisors.append(i)
            if n // i != i:
                upper_divisors.append(n // i)
    return lower_divisors + upper_divisors[::-1]

for divisor in get_divisors(n)[1:]:
    tmp = n
    while tmp % divisor == 0:
        tmp //= divisor
    if tmp % divisor == 1:
        ans += 1

print(ans)