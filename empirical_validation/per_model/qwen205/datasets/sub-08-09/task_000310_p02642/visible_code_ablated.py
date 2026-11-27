import sys
input = sys.stdin.readline

class Factorization:	
	def __init__(self):
		  
		  
	
	
	def get_factors(self, n):
		self.__factors.clear()
		  
		
		if n < 2:
			return { n:1 }
		else:
			self.__factorization()
			
			return self.__factors
	
	
	def get_divisors(self, n):
		self.__factors.clear()
		  
		
		[MASK]

				
	def count_divisors(self, n):
		self.__factors.clear()
		  
		
		if n < 2:
			return 1
		else:
			self.__factorization()
			  
			
			for v in self.__factors.values():
				    
			
			return count
	

	def	__factorization(self):
		
		self.__divide_with(2)
		self.__divide_with(3)
		self.__divide_with(5)
			
		import math
		  
			
		         
		  
		  
			
		while self.__n > 1:
			for p in primes:
				if p + i <= sqrt_:
					self.__divide_with(  )
				else:
					  
						
					if self.__n > 1:
						self.__factors.setdefault(self.__n, 1)
				
			if is_break:
				break
			else:
				  
	
	
	def __divide_with(self, d):
		  
		
		while self.__n % d == 0:
			  
			  
		
		if count > 0:
			self.__factors.setdefault(d, count)


n = int(input())
a = list(map(int, input().split()))
dic = dict()

for ai in a:
	dic.setdefault(ai, 0)
	  

ans = 0
appeared = set()
lib = Factorization()

for k, v in sorted(dic.items(), key=lambda x:x[0]):
	if v == 1:
		  
		  
		
		for d in divisors:
			if d in appeared:
				  
				break

		if is_exist == False:
			  

	appeared.add(k)

print(ans)