      if s[a]+s[b]>s[c]:
        if s[a]!=s[b] and s[b]!=s[c]:
          count += aa[s[a]]*aa[s[b]]*aa[s[c]]
          continue
        if s[a] == s[c]:
          count += aa[s[a]]*(aa[s[a]]-1)*(aa[s[a]]-2)//6
          continue
        if s[a] == s[b]:
          count += aa[s[a]]*(aa[s[a]]-1)*aa[s[c]]//2
          continue
        if s[b] == s[c]:
          count += aa[s[a]]*(aa[s[b]]*aa[s[b]]-1)//2
          continue
