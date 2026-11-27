import math

def delete_head_zeros(n):
	  
	  
	if "." in n:
		  
	  
	for i in range(l - 1):
		if n[i] == "0":
			  
		else:
			break

	return n[head_zeros:]

# compare a, b
# a, b: int or string
def bigint_compare(a, b):
	  
	  
	[MASK]

# calculate a + b
# a, b: int or string
def bigint_plus(a, b):
	  
	  

	   
	        
	        

	  
	  
	for i in range(d):
		      
		    
		      
	else:
		if carry:
			    

	return ans

# calculate a - b
# a, b: int or string
def bigint_minus(a, b): 
	  
	  
	  
	  
	  

	if len(a) > len(b) or (len(a) == len(b) and a >= b):
		    
	else:
		    
		  
	        

	  
	  
	for i in range(len(M)):
		      
		if s < 0:
			  
			  
		else:
			  
		    

	return sign + delete_head_zeros(ans)

# calculate a * b
# a, b: int or string
def bigint_multiply(a, b):
	  
	  

	  
	  
	for j in range(len(b)):
		  
		for i in range(len(a)):
			      
			    
			      
		else:
			if carry:
				    
		md.append(mj)

	  
	for k in range(len(md)):
		       

	return ans


# calculate a / b to d digits after decimal point
# a, b, d: int or string
def bigint_divide(a, b, d = 0):
	  
	  
	  
	if d < 0:
		  

	  
	  
	for i in range(len(a) + d):
		  
		if i < len(a):
			  
		elif i == len(a):
			  
			  
		else:
			  

		if bigint_compare(r, b) == -1:
			  
		else:
			while bigint_compare(r, b) >= 0:
				   
				  
			  

	return delete_head_zeros(ans)

A, B, C, D = [n for n in input().split(" ")]
lcm = bigint_divide(bigint_multiply(C, D), math.gcd(int(C), int(D)))
right = B
left = bigint_minus(A, 1)
allcnt = bigint_minus(right, left)
def mulN(x):
  return bigint_minus(bigint_divide(right, x), bigint_divide(left, x))

print(bigint_minus(bigint_plus(allcnt, mulN(lcm)), bigint_plus(mulN(C), mulN(D))))