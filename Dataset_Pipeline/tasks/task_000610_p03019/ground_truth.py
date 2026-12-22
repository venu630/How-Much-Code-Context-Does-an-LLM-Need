if point_Taka + b*l >= point_Aoki:
    q, mod = divmod(point_Aoki - point_Taka,l)
    ans += q
    if mod != 0:
        ans += 1
else:
    point_Taka += b * l
    ans += b
    q, mod = divmod(point_Aoki - point_Taka,u)
    ans += q
    if mod != 0:
        ans += 1
