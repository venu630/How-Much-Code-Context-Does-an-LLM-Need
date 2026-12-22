for l in range(1, n + 1):
    ret = 0
    for k in range(0, l + 1):
        cumsum = (sterling_number[l][k] + (k + 1) * sterling_number[l][k + 1] % mod) % mod
        cumsum = cumsum * pow(pow(2, n - l, mod), k, mod) % mod
        cumsum = cumsum * pow(2, pow(2, n - l, mod), mod) % mod
        ret = (ret + cumsum) % mod
    ret = ret * n_combination_list[l] % mod
    if l % 2:
        ret *= -1
    ans = (ans + ret) % mod
