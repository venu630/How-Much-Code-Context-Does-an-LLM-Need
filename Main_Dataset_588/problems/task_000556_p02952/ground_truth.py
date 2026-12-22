    if N < 10**1:
        result = N
    elif N >= 10**1 and N < 10**2:
        result = 9
    elif N >= 10**2 and N < 10**3:
        result = (N % 10**2) + 1 + 9
    elif N >= 10**3 and N < 10**4:
        result = 909
    elif N >= 10**4 and N < 10**5:
        result = (N % 10**4) + 1 + 909
    elif N >= 10**5 and N < 10**6:
        result = 90909
