    while i>=0:
        temp=n//(26**i)
        if temp>=1 or n%26==0:
            if n>=27 and temp<=25:
                ans.append(temp+1)
            else:
                ans.append(temp)
            n-=(26**i)*(temp)
        else:
            ans.append(1)


        i-=1
