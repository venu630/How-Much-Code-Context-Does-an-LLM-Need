while True:
    N = int(input())
    if N==0:
        break
    A = [int(x) for x in input().split()]

    ans = 1145141919

    A.sort()

    for i in range(N-1):
        if ans > abs(A[i]-A[i+1]):
            ans = abs(A[i]-A[i+1])

    print(ans)
