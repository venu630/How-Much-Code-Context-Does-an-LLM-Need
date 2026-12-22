from collections import defaultdict
from math import gcd


         
         
         

        witnesses = [2, 7, 61]
        witnesses = [2, 3, 5, 7, 11, 13, 17]
        witnesses = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]

    d = n - 1
    d = d // (d & -d)

    [MASK]
     


         
    m = 1<<n.bit_length() // 8 + 1
                   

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
                 
                   
     

    prime_dict = defaultdict(int)
    i = 2
            n //= i
            prime_dict[i] += 1
        i += 1 + i % 2
            
                prime_dict[n] = n = 1
                
            j = find_factor_rho(n)
                n //= j
                prime_dict[j] += 1
        prime_dict[n] += 1
     


  input()
    ans *= value + 1


    lower_divisors = []
    upper_divisors = []
            lower_divisors.append(i)
                upper_divisors.append(n // i)
       

    tmp = n
        tmp //= divisor
        ans += 1

print(ans)