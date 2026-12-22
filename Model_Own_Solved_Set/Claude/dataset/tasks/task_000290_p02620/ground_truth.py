    for i, days in enumerate(t_days):
        last = 0
        score = 0
        for d in days[1:]:
            delta = d - last - 1
            # print(i, d, delta)
            score += delta * (delta + 1)
            last = d
        # print(i, score)
        score = score * c[i] // 2
        t_score.append(score)
