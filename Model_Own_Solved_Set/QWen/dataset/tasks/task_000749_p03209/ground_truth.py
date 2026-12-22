    if n == 0:
        x == 0
        ans += 1
    elif burger_cnt_list[n - 1] <= x:
        # 全部食べる場合
        ans += patty_cnt_list[n - 1]
        x -= burger_cnt_list[n - 1]
    else:
        # 一部しか食べない場合は再帰
        ans += rec(n - 1, x)
