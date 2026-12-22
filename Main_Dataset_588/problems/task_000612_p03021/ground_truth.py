        if ud > 0:
            usd = us + ud
            if usd == md1 and uc == mc1:
                md, mc = md2, mc2
            else:
                md, mc = md1, mc1
            mdf = md - mc * 2
            td = dist - usd
            hd = td // 2
            if hd - mc < mdf:
                hd = td - md + mc
            second_dfs(u, v, td + (all_stones - us), hd)
