        if not d%2:
            res = -float("inf")
            for i in l:
                res = max(res,a[i]+dfs(d+1,m^p[i]))
            dp[m] = res
            return dp[m]
        else:
            res = float("inf")
            for i in l:
                res = min(res,-a[i]+dfs(d+1,m^p[i]))
            dp[m] = res
            return dp[m]
