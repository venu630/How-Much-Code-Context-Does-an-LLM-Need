
class Factorization:	
	def __init__(self):
		self.__factors=dict()
		self.__n=0
	
	
	def get_factors(self, n):
		self.__factors.clear()
		self.__n=n
		
			  
			self.__factorization()
			
			 
	
	
	def get_divisors(self, n):
		self.__factors.clear()
		self.__n=n
		
		[MASK]

				
	def count_divisors(self, n):
		self.__factors.clear()
		self.__n=n
		
			 
			self.__factorization()
			count=1
			
				count*=v+1
			
			 
	

	def	__factorization(self):
		
		self.__divide_with(2)
		self.__divide_with(3)
		self.__divide_with(5)
			
		sqrt_=math.floor(math.sqrt(self.__n))
			
		primes= [7,11,13,17,19,23,29,31]
		i=0
		is_break=False
			
					self.__divide_with(p+i)
					is_break=True
						
						self.__factors.setdefault(self.__n,1)
				
				
				i+=30
	
	
	def __divide_with(self, d):
		count=0
		
			self.__n//=d
			count+=1
		
			self.__factors.setdefault(d,count)


input()
input()

	dic.setdefault(ai,0)
	dic[ai]+=1


		divisors=lib.get_divisors(k)
		is_exist=False
		
				is_exist=True
				

			ans+=1

	appeared.add(k)

print(ans)