        if s[now] == 'o' and ans[now] == 'S':
            if ans[now-1] == ans[0]:
                return ans
            else: return '-1'
        elif s[now] == 'o' and ans[now] == 'W':
            if ans[now-1] != ans[0]:
                return ans
            else: return '-1'
        elif s[now] == 'x' and ans[now] == 'S':
            if ans[now-1] != ans[0]:
                return ans
            else: return '-1'
        elif s[now] == 'x' and ans[now] == 'W':
            if ans[now-1] == ans[0]:
                return ans
            else: return '-1'
        else:
            return '-1'
