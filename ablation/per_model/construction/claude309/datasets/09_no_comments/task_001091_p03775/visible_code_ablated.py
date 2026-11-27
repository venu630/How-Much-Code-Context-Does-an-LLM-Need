import sys
input = sys.stdin.readline

class Factorization:	
	def __init__(self):
		self.__factors = dict()
		self.__n = 0
	
	
	def get_factors(self, n):
		self.__factors.clear()
		self.__n = n
		
		if n < 2:
			return { n:1 }
		else:
			self.__factorization()
			
			return self.__factors
	
	
	def get_divisors(self, n):
		self.__factors.clear()
		self.__n = n
		
		[MASK]

				
	def count_divisors(self, n):
		self.__factors.clear()
		self.__n = n
		
		if n < 2:
			return 1
		else:
			self.__factorization()
			count = 1
			
			for v in self.__factors.values():
				count *= v + 1
			
			return count
	

	def	__factorization(self):
		
		self.__divide_with(2)
		self.__divide_with(3)
		self.__divide_with(5)
			
		import math
		sqrt_ = math.floor(math.sqrt(self.__n))
			
		primes = [7, 11, 13, 17, 19, 23, 29, 31]
		i = 0
		is_break = False
			
		while self.__n > 1:
			for p in primes:
				if p + i <= sqrt_:
					self.__divide_with(p + i)
				else:
					is_break = True
						
					if self.__n > 1:
						self.__factors.setdefault(self.__n, 1)
				
			if is_break:
				break
			else:
				i += 30
	
	
	def __divide_with(self, d):
		count = 0
		
		while self.__n % d == 0:
			self.__n //= d
			count += 1
		
		if count > 0:
			self.__factors.setdefault(d, count)


n = int(input())

lib = Factorization()
divisors = lib.get_divisors(n)
divisors.sort()

ans = len(str(n))

for a in divisors:
	if a > n / 2:
		break
	else:
		b = n // a
		f = max(len(str(a)), len(str(b)))
		ans = min(ans, f)

print(ans)