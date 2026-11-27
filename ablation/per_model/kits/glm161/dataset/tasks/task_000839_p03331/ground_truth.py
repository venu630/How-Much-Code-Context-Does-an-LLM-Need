for i in range(n//2):
    a = i + 1
    b = n - a
    a = str(a)
    b = str(b)
    a = list(a)
    b = list(b)
    a = sum(list(map(int,a)))
    b = sum(list(map(int,b)))
    m = min(m,a+b)
