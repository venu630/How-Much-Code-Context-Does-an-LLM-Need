        if root[0]-1 is now_tenboudai or root[1]-1 is now_tenboudai:
            arrived_list.append(root)

            if root[0]-1 is now_tenboudai:
                target = root[1]-1
            else:
                target = root[0]-1

            # 自分より高いなら再帰的調査
            if h[now_tenboudai] < h[target]:
                not_max[now_tenboudai] = 1
                dfs(target)

            # 自分より低いならフラグだけ立てる
            else:
                not_max[target] = 1
