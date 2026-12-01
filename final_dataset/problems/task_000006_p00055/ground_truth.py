for ans in N:
    pre = ans
    for i in range(2,11):
        if i % 2 == 0:
            pre = (pre*2)
            ans += pre
        else:
            pre = (pre/3)
            ans += pre
    print(ans)
