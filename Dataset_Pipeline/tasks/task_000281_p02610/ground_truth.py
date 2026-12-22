            if bit3.interval_sum(ki, n) == 0:
                continue
            else:
                idx2 = bit3.search_r(ki, n)
                if bit2.get(idx2) and bit2.search_l(0, idx2):
                    bit2.add(idx2, 1)
                    nxt_idx2 = bit2.search_l(0, idx2 - 1)
                    bit2.add(nxt_idx2, -1)
                bit3.add(idx2, -1)
                ans += d
