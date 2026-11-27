import sys

		self.__factors = dict()
		self.__n = 0
	
	
		self.__factors.clear()
		self.__n = n
		
			   
			self.__factorization()
			
			 
	
	
		self.__factors.clear()
		self.__n = n
		
		[MASK]

				
		self.__factors.clear()
		self.__n = n
		
			 
			self.__factorization()
			count = 1
			
			for v in self.__factors.values():
				count *= v + 1
			
			 
	

		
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
					self.__divide_with(p + i)
					is_break = True
						
						self.__factors.setdefault(self.__n, 1)
				
				
				i += 30
	
	
		count = 0
		
		while self.__n % d == 0:
			self.__n //= d
			count += 1
		
			self.__factors.setdefault(d, count)


  input()

divisors.sort()


for a in divisors:
		
		b = n // a
		f = max(len(str(a)), len(str(b)))
		ans = min(ans, f)

print(ans)