while True:
    s = input()
    if s == '-':
        break
    m = int(input())
    for i in range(m):
        h = int(input())
        a = s[h:]
        b = s[:h]
        s = a + b
        #print(a,b)
    ans.append(s)
