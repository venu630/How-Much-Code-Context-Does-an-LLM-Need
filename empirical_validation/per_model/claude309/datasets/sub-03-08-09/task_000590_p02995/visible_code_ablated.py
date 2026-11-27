import math

	  
	  
	if "." in n:
		  
	  
	for i in range(l - 1):
		if n[i] == "0":
			  
		else:
			break

	return n[head_zeros:]

	  
	  
	[MASK]

	  
	  

	   
	        
	        

	  
	  
	for i in range(d):
		      
		    
		      
	else:
		if carry:
			    

	return ans

	  
	  
	  
	  
	  

	if len(a) > len(b) or (len(a) == len(b) and a >= b):
		    
	else:
		    
		  
	        

	  
	  
	for i in range(len(M)):
		      
		if s < 0:
			  
			  
		else:
			  
		    

	return sign + delete_head_zeros(ans)

	  
	  

	  
	  
	for j in range(len(b)):
		  
		for i in range(len(a)):
			      
			    
			      
		else:
			if carry:
				    
		md.append(mj)

	  
	for k in range(len(md)):
		       

	return ans


	  
	  
	  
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
  return bigint_minus(bigint_divide(right, x), bigint_divide(left, x))

print(bigint_minus(bigint_plus(allcnt, mulN(lcm)), bigint_plus(mulN(C), mulN(D))))