    if len(S) == 26:
        if list(S) == list(reversed(list(string.ascii_lowercase))):
            print(-1)
            return
        i = 0
        for i in reversed(range(25)):
            if S[i] < S[i+1]:
                break
        ans = S[:i]
        ans += sorted(S[i+1:])[0]
        print(ans)
        return
    else:
        T = Counter(S)
        for c in string.ascii_lowercase:
            if T[c] == 0:
                print(S + c)
                return
