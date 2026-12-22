    for i in range(100):
        if n % cur != 0:
            result.append(1)
            n -= cur/(-2)
        else:
            result.append(0)
        cur *= -2

        if abs(cur) > abs(N) * 10:
            break
