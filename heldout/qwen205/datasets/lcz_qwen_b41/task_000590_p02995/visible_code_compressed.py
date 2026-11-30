# ... 



def bigint_compare(a, b):
	a = delete_head_zeros(a)
	b = delete_head_zeros(b)
	[MASK]

# calculate a + b
# a, b: int or string


def bigint_plus(a, b):

	# ... 

	return ans
 

# calculate a - b
# a, b: int or string

# ... 


def bigint_multiply(a, b):
	a = str(a)
	b = str(b)
 

	# ... 

	return ans
 


# calculate a / b to d digits after decimal point

# a, b, d: int or string


def bigint_divide(a, b, d = 0):
	a = str(a)
	b = str(b)
	d = int(d)
	if d < 0:
		d = 0

	ans = ""
	r = ""
	for i in range(len(a) + d):
		q = 0
		if i < len(a):
			r += a[i]
		elif i == len(a):
			ans += "."
			r += "0"
		else:
			r += "0"

		if bigint_compare(r, b) == -1:
			ans += str(q)
		else:
			while bigint_compare(r, b) >= 0:
				r = bigint_minus(r, b)
				q += 1
			ans += str(q)

	return delete_head_zeros(ans)

A, B, C, D = [n for n in input().split(" ")]
lcm = bigint_divide(bigint_multiply(C, D), math.gcd(int(C), int(D)))
right = B
left = bigint_minus(A, 1)
allcnt = bigint_minus(right, left)


def mulN(x):
  return bigint_minus(bigint_divide(right, x), bigint_divide(left, x))

print(bigint_minus(bigint_plus(allcnt, mulN(lcm)), bigint_plus(mulN(C), mulN(D))))