            if all(work):
                # 自点と次点のペアを解消する
                matches[next] = -1
                matches[now] = -1
                # 次点と次の点を繋げる
                matches[next] = next2
                matches[next2] = next
                # 自点と前の点を繋げる
                matches[before] = now
                matches[now] = before
