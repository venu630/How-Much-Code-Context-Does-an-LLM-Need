# ... 


def F(n):

    if n==0:
        tmp_ans = 0
    else:
        true_count = (n+1)//2
        [MASK]
 

    return tmp_ans
 
max_digit = 0
num = b

    # ... 

for i in range(max_digit):
    if (a_digits[i] == 1 and b_digits[i] == 1) or (a_digits[i] == 0 and b_digits[i]==0):
        digits.append(0)
    else:
        digits.append(1)
 

    # ... 


 
def xor_0(a,b):

    if((b-a+1)//2)%2 == 0:
        if (b-a+1)%2==0:
            digit = 0
        else:
            if a%2==0:
                # 0 xor 0
                digit = 1
            else:
                # 1 xor 1
                digit = 1
    else:
        if (b-a+1)%2==0:
            digit = 1
        else:
            if a%2==0:
                # 0 xor 0
                digit = 1
            else:

                # 0 xor 1
                digit = 0
 

    return digit
 

    # ... 


 
def digit_xor(a,b,i):

    if i == 0:
        return xor_0(a,b)
    else:
        count = 0
        posi_a = a%(2**(i+1))
        if posi_a>2**i:
            count += 2**i-a+1
        elif posi_a==0:
            pass
        else:
            count += 2**i
 

    # ... 

    if count%2==0:
        return 0
    else:
        return 1
 

    # ... 