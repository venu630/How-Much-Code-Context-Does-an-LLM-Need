#!/usr/bin/env python3
import sys
sys.setrecursionlimit(10**6)
INF = 10 ** 9 + 1  # sys.maxsize # float("inf")
MOD = 10 ** 9 + 7


def debug(*x):
    print(*x, file=sys.stderr)


def solve(N, SS):
    from collections import defaultdict
    SS.sort(key=lambda s: -len(s))
    debug(": SS", SS)
    ret = 0
    table = defaultdict(lambda: defaultdict(set))
    shortest = INF
    for i, s in enumerate(SS):
        l = len(s)
        if shortest == INF:
            shortest = l
            table[l][s] = set([i])
        elif shortest == l:
            ret += len(table[l][s])
            table[l][s].add(i)

        elif shortest > l:
            # progress DP
            Looking at this problem, I need to understand what it means for Limak to "obtain one string from the other".

            From the example: `abcxyx → acxyx → cxyx → cyx`, Limak can remove one of the first two characters repeatedly. This means:
            - From a string `s`, we can remove either the 1st character (index 0) or the 2nd character (index 1)
            - We can repeat this process any number of times

            So string `A` can be obtained from string `B` if `A` is a subsequence of `B` that can be formed by repeatedly removing characters from positions 0 or 1 of the current string.

            Key insight: This operation is equivalent to being able to remove any prefix of length 0, 1, or 2, then repeat. But more simply, this means we can remove any set of characters as long as at any step, we only remove characters from the first two positions of the current string.

            Actually, let me think differently. If we can only remove from the first two positions, what strings can we get from a given string?

            For example, from "abcxyx":
            - Remove pos 0: "bcxyx"
            - Remove pos 1: "acxyx" 
            - From "acxyx": remove pos 0 → "cxyx", remove pos 1 → "axyx"
            - From "cxyx": remove pos 0 → "xyx", remove pos 1 → "cyx"

            So "cyx" is reachable from "abcxyx".

            What's the pattern? Notice that in the final string "cyx", the relative order is preserved, and importantly, for any character in the resulting string, all characters that were originally before it in the source string and are not in the result must have been removable via the "first two positions" rule.

            Actually, there's a simpler characterization: A string `t` can be obtained from string `s` if and only if `t` is a subsequence of `s` AND the positions of characters of `t` in `s` form a sequence where no gap between consecutive chosen positions is larger than 2.

            Wait, let me reconsider. When we can only remove from the first two positions, this is equivalent to: we can remove any prefix of length 0, 1, or 2, then repeat. So the process is: at each step, the remaining string starts at some position `i`, and we can remove positions `i` or `i+1`, so the next remaining string starts at position `i+1` or `i+2`.

            Therefore, if we start with string `s` of length `n`, and we want to end with string `t`, then `t` must be a subsequence of `s` where if `t[j]` corresponds to `s[pos_j]`, then `pos_{j+1} - pos_j ≤ 2` for all `j`, and `pos_0 ≤ 1` (since we can start by removing 0 or 1 characters from the beginning).

            But actually, since we can remove 0 characters initially, `pos_0` can be 0 or 1. And since each step we advance by 1 or 2 positions, the condition is that `pos_{j+1} - pos_j ∈ {1, 2}`.

            So `t` can be obtained from `s` if:
            1. `t` is a subsequence of `s`
            2. There exists a way to match characters of `t` to characters of `s` such that consecutive matches are at most 2 positions apart in `s`, and the first match is at position 0 or 1 in `s`.

            But checking this for all pairs would be O(N^2 * len) which is too slow given constraints (N up to 200,000, total length ≤ 10^6).

            Looking at the code structure, it seems to be using a DP approach with a table indexed by length and string. The code sorts strings by descending length, then processes them.

            The key insight from competitive programming: This operation is equivalent to being able to delete any prefix of length 0, 1, or 2 repeatedly. So from string `s`, we can get any string `t` such that `t` is a suffix of some string obtained by repeatedly removing 1 or 2 characters from the front.

            Actually, there's a well-known result: A string `t` can be obtained from string `s` using this operation if and only if `t` is a subsequence of `s` and `|s| - |t| ≤ 2 * (number of characters in t that are "critical")`... no.

            Let me think about the reverse process: Starting from `t`, what strings can reach `t`? We can insert 1 or 2 characters at the beginning. So the set of strings that can reach `t` is all strings that can be formed by repeatedly prepending 1 or 2 characters to `t`.

            So for a string `t`, the strings that can obtain `t` are those that have `t` as a suffix of some string in the closure under "prepend 1 or 2 chars".

            But more practically, for a string `s` to be able to obtain `t`, we need that `t` is a subsequence of `s` and the "greedy matching" from left to right satisfies that each character of `t` is found within 2 positions of where we expect it.

            Actually, there's a simpler way: We can simulate the process greedily. To check if `t` can be obtained from `s`, we can use a two-pointer approach where we try to match `t` in `s`, and at each step, we can skip 1 or 2 characters from `s` (since we can remove 1 or 2 characters from the front).

            Wait, no: when we remove characters, we're removing from the front of the current string, so it's more like: we want to find if `t` is a subsequence of `s` where the gaps between matched positions are at most 2.

            Let me verify with the example:
            - `s = "abcxyx"`, `t = "cyx"`
            - Can we match? `c` at position 2, `y` at position 4, `x` at position 5. Gaps: 2-0=2 (but we need to start at position ≤1), 4-2=2, 5-4=1. Since we can start by removing 2 characters (positions 0 and 1), then we have "cxyx", then remove position 1 (x), get "cyx". So yes.

            The condition is: there exists a matching where the first character of `t` is matched to position 0 or 1 in `s`, and each subsequent character is matched to a position at most 2 more than the previous match.

            So algorithm to check if `t` can be obtained from `s`:
            - Let `i = 0` (pointer in `s`), `j = 0` (pointer in `t`)
            - While `j < len(t)` and `i < len(s)`:
              - If `s[i] == t[j]`, then `j += 1`, `i += 1`
              - Else if `i < len(s) - 1` and `s[i+1] == t[j]`, then `j += 1`, `i += 2` (skip 1 char)
              - Else if `i < len(s) - 2` and `s[i+2] == t[j]`, then `j += 1`, `i += 3` (skip 2 chars)
              - Else: fail
            - But this greedy might not work because we might need to skip differently.

            Actually, the correct approach is to use dynamic programming or BFS to check if we can match `t` in `s` with the constraint that we can skip at most 2 characters at a time from the front.

            But given the constraints (total length ≤ 10^6), we need an efficient solution.

            Looking at the code structure again:
            - It sorts strings by descending length
            - Uses a table indexed by length and string
            - For each string `s`, it seems to be checking if there are existing strings of the same length or shorter lengths that can be obtained from `s` or that `s` can be obtained from them

            The key insight from known problems: This operation is equivalent to `t` being a subsequence of `s` where the subsequence indices satisfy `pos[i+1] - pos[i] ≤ 2` and `pos[0] ≤ 1`.

            But there's a known trick: For a string `s`, the set of strings that can be obtained from `s` are exactly the strings that are suffixes of strings in the set generated by repeatedly removing 1 or 2 characters from the front.

            Actually, I recall a similar problem: the answer is that `t` can be obtained from `s` if and only if `t` is a subsequence of `s` and `|s| - |t| ≤ 2 * (number of "runs" or something)`... no.

            Let me think about the reverse: What strings can reach a given `t`? We can prepend 1 or 2 characters. So the set is all strings of the form `X + t` where `X` is any string that can be formed by repeatedly prepending 1 or 2 characters to the empty
            ret += len(table[l][s])
            table[l][s].add(i)

        else:
            raise NotImplementedError

    return ret


def main():
    # parse input
    N = int(input())
    SS = []
    for i in range(N):
        SS.append(input().strip().decode('ascii'))
    print(solve(N, SS))


def f(s):
    from collections import deque
    q = deque([s])
    while q:
        x = q.popleft()
        if len(x) > 1:
            q.append(x[0] + x[2:])
            q.append(x[1:])
        print(x)


# tests
T1 = """
3
abcxyx
cyx
abc
"""
TEST_T1 = """
>>> as_input(T1)
>>> main()
1
"""

T2 = """
6
b
a
abc
c
d
ab
"""
TEST_T2 = """
>>> as_input(T2)
>>> main()
5
"""


def _test():
    import doctest
    doctest.testmod()
    g = globals()
    for k in sorted(g):
        if k.startswith("TEST_"):
            doctest.run_docstring_examples(g[k], g)


def as_input(s):
    "use in test, use given string as input file"
    import io
    f = io.StringIO(s.strip())
    g = globals()
    g["input"] = lambda: bytes(f.readline(), "ascii")
    g["read"] = lambda: bytes(f.read(), "ascii")


input = sys.stdin.buffer.readline
read = sys.stdin.buffer.read

if sys.argv[-1] == "-t":
    print("testing")
    _test()
    sys.exit()

main()
