import math

	n = str(n)
	l = len(n)
		l = n.find(".")
	head_zeros = 0
			head_zeros += 1
			

	 

	a = delete_head_zeros(a)
	b = delete_head_zeros(b)
	[MASK]

	a = str(a)
	b = str(b)

	d = max([len(a), len(b)])
	a = '0' * (d - len(a)) + a
	b = '0' * (d - len(b)) + b

	ans = ""
	carry = 0
		s = int(a[-i-1]) + int(b[-i-1]) + carry
		carry = s // 10
		ans = str(s % 10) + ans
			ans = str(carry) + ans

	 

	a = str(a)
	b = str(b)
	M = []
	m = []
	sign = ""

		[M, m] = [a, b]
		[M, m] = [b, a]
		sign = "-"
	m = '0' * (len(M) - len(m)) + m

	ans = ""
	borrow = 0
		s = int(M[-i-1]) - int(m[-i-1]) - borrow
			borrow = 1
			s += 10
			borrow = 0
		ans = str(s) + ans

	   

	a = str(a)
	b = str(b)

	md = []
	carry = 0
		mj = ""
			m = int(a[-i-1]) * int(b[-j-1]) + carry
			carry = m // 10
			mj = str(m % 10) + mj
				mj = str(carry) + mj
		md.append(mj)

	ans = 0
		ans = bigint_plus(md[k] + "0" * k, ans)

	 


	a = str(a)
	b = str(b)
	d = int(d)
		d = 0

	ans = ""
	r = ""
		q = 0
			r += a[i]
			ans += "."
			r += "0"
			r += "0"

			ans += str(q)
				r = bigint_minus(r, b)
				q += 1
			ans += str(q)

	 

         input() 
      

print(bigint_minus(bigint_plus(allcnt, mulN(lcm)), bigint_plus(mulN(C), mulN(D))))