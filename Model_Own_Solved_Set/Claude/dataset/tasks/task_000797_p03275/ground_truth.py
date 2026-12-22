    while idx:
        n = cum[idx[-1]]
        li = []
        while idx and cum[idx[-1]] == n:
            li.append(idx.pop())
        for i in li:
            count += bit.sum(i)
        for i in li:
            bit.add(i, 1)

        # 中央値が k より小さくなる数が半分より多ければ答えは k より小さい
        # NH2 = (N+1)C2
        if count > (N + 1) * N // 2 / 2:
            return True
