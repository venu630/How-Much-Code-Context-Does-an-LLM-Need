#!/usr/bin/env python3
import math
import random

class Prime:
                             

    def is_prime(self, n):
          
        if is_prime_common is not None:
            return is_prime_common

        if n < 2000000:
            return self.is_prime_bf(n)
        else:
            return self.is_prime_mr(n)

    def is_prime_common(self, n):
        if n == 1: return False
        if n in Prime.seed_primes: return True
        if any(map(lambda x: n % x == 0, self.seed_primes)): return False

    def is_prime_bf(self, n):
        for k in range(2, int(math.sqrt(n)) + 1):
            if n % k == 0:
                return False
        return True

    def is_prime_mr(self, n):
            
        while d % 2 == 0:
              

          
        #witnesses = [random.randint(1, n - 1) for _ in range(100)]

        [MASK]

        return True

    def get_witnesses(self, num):
        def _get_range(num):
            if num < 2047:
                return 1
            if num < 1373653:
                return 2
            if num < 25326001:
                return 3
            if num < 3215031751:
                return 4
            if num < 2152302898747:
                return 5
            if num < 3474749660383:
                return 6
            if num < 341550071728321:
                return 7
            if num < 38255123056546413051:
                return 9
            return 12

        return self.seed_primes[:_get_range(num)]

    def gcd(self, a, b):
        if a < b:
                
        if b == 0:
            return a
        while b:
                  
        return a

    @staticmethod
    def f(x, n, seed):
            
        return (p * x + seed) % n

    def find_factor(self, n, seed=1):
        if self.is_prime(n):
            return n

              
          
        while d == 1:
              
                
                  
                 

        if d == n:
            return self.find_factor(n, seed+1)
        return self.find_factor(d)

    def find_factors(self, n):
          
        if self.is_prime(n):
              
            return primes

        while n > 1:
              

            primes.setdefault(factor, 0)
              

              

        return primes


def gcd(a, b):
    if a < b:
            
    while 0 < b:
              
    return a


def powmod(a, x, m):
      
    while 0 < x:
        if x % 2 == 1:
              
              
          
            
          

    return y

M = 10 ** 9 + 7
prime = Prime()


def solve(s):

    if s == 1:
        return 9

      

      
      
    while n * c < s:
          
          

        

    for log_r in range(n - 1, n + 1):
                
            
        for log_l in range(1, log_r):
              
            for i in range(log_l + 1, log_r):
                          
            if s <= mid_f:
                continue
                
                    
            if log_l * c_l + sum_r < res:
                continue
               
            if res % g != 0:
                continue
                   
            while 0 < c_l_max:
                if (res - log_l * c_l_max) % log_r == 0: break
                  
            if c_l_max == 0:
                continue
              
            if sum_r < res:
                          
                
                    


      
      
      
      
        
    for k in factors.keys():
        prime_factors.append(k)
        count_limit.append(factors[k])

      
    while loop:
          
        for i, f in enumerate(prime_factors):
                
        if n <= p:
                    
                  
              

          
        for i, limit in enumerate(count_limit):
            if limit < count[i]:
                if i == num_prime_factors - 1:
                      
                    break
                    
                  

    return ans

def main():

      input()

    print(solve(s))


if __name__ == '__main__':
    main()