import sys
input = sys.stdin.readline



class Factorization:	

# ... 


	
	
	def get_factors(self, n):
		# [summary] 素因数分解した結果を、辞書([素因数, 指数]...)で返す
		self.__factors.clear()
		self.__n = n
		
		if n < 2:
			# 2より小さい数の場合、素因数分解できない
			return { n:1 }
		else:
			self.__factorization()
			
			return self.__factors


	
	
	def get_divisors(self, n):
		# [summary] 約数をリストに列挙
		self.__factors.clear()
		self.__n = n
		
		[MASK]



				
	def count_divisors(self, n):
		# [summary] 約数の個数を返す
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

# ... 

	def __divide_with(self, d):
		count = 0
		

	# ... 


# D - Not Divisible

n = int(input())
a = list(map(int, input().split()))
dic = dict()
 

	# ... 

		for d in divisors:
			if d in appeared:
				is_exist = True
				break
 

		if is_exist == False:
			ans += 1
 

	appeared.add(k)
 

	# ... 