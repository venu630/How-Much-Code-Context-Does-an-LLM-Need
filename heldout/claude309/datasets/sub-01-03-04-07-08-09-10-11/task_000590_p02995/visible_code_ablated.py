	
	
		
	
	for i in range(l - 1):
			
			
	 
	
	
	[MASK]
	
	
	
	 
	 
	
	
	for i in range(d):
		
		
		
	else:
			
	 
	
	
	 
	 
	
		 
		 
		
	 
	
	
	for i in range(len(M)):
		
			
			
			
		
	 
	
	
	 
	
	for j in range(len(b)):
		
		for i in range(len(a)):
			
			
			
		else:
				
		md.append(mj)
	
	for k in range(len(md)):
		
	 
	
	
	
		
	
	
	for i in range(len(a) + d):
		
			
			
			
			
			
			while bigint_compare(r, b) >= 0:
				
				
			
	 
A,B,C,D= [n for n in input().split(" ")]
lcm = bigint_divide(bigint_multiply(C, D), math.gcd(int(C), int(D)))
right = B
left = bigint_minus(A, 1)
allcnt = bigint_minus(right, left)
   
print(bigint_minus(bigint_plus(allcnt, mulN(lcm)), bigint_plus(mulN(C), mulN(D))))