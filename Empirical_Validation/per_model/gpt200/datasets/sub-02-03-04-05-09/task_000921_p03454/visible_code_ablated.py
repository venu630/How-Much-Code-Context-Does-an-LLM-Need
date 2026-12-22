import math
import random

    seed_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]

        is_prime_common = self.is_prime_common(n)
            return is_prime_common

            return self.is_prime_bf(n)
            return self.is_prime_mr(n)

        return False
        return True
        return False

                return False
        return True

        d = n - 1
            d //= 2

        witnesses = self.get_witnesses(n)

        [MASK]

        return True

                return 1
                return 2
                return 3
                return 4
                return 5
                return 6
                return 7
                return 9
            return 12

        return self.seed_primes[:_get_range(num)]

            a, b = b, a
            return a
            a, b = b, a % b
        return a

    @staticmethod
        p = Prime.seed_primes[seed % len(Prime.seed_primes)]
        return (p * x + seed) % n

            return n

        x, y, d = 2, 2, 1
        count = 0
            count += 1
            x = self.f(x, n, seed)
            y = self.f(self.f(y, n, seed), n, seed)
            d = self.gcd(abs(x - y), n)

            return self.find_factor(n, seed+1)
        return self.find_factor(d)

        primes = {}
            primes[n] = 1
            return primes

            factor = self.find_factor(n)

            primes.setdefault(factor, 0)
            primes[factor] += 1

            n //= factor

        return primes


        a, b = b, a
        a, b = b, a % b
    return a


    y = 1
            y *= a
            y %= m
        x //= 2
        a = a ** 2
        a %= M

    return y




        return 9

    ans = 0

    n = 1
    c = 9
        n += 1
        c *= 10

    ans += s // n

        c_r = 9 * 10 ** (log_r - 1)
        sum_r = log_r * c_r
            mid_f = 0
                mid_f += i * 9 * 10 ** (i - 1)
                continue
            res = s - mid_f
            c_l = 9 * 10 ** (log_l - 1)
                continue
            g = gcd(log_r, log_l)
                continue
            c_l_max = min(c_l, (res - 1) // log_l)
                break
                c_l_max -= 1
                continue
            c_l_min = 1
                c_l_min = (res - sum_r + log_l - 1) // log_l
            div = log_r // g
            ans += (c_l_max - c_l_min + div) // div


    factors = prime.find_factors(s)
    num_prime_factors = len(factors)
    prime_factors = []
    count_limit = []
    count = [0] * num_prime_factors
        prime_factors.append(k)
        count_limit.append(factors[k])

    loop = True
        p = 1
            p *= f ** count[i]
            ans += 9 * powmod(10, p - 1, M)
            ans += M - s // p
            ans %= M

        count[0] += 1
                    loop = False
                    break
                count[i + 1] += 1
                count[i] = 0

    return ans


    s = int(input())

    print(solve(s))


    main()