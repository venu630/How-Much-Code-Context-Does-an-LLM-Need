# -*- coding: utf-8 -*-
import sys
import math
import os
import itertools
import string
import heapq
import _collections
from collections import Counter
from collections import defaultdict
from functools import lru_cache
import bisect
import re
import queue


class Scanner():
    @staticmethod
    def int():
        return int(sys.stdin.readline().rstrip())

    @staticmethod
    def string():
        return sys.stdin.readline().rstrip()

    @staticmethod
    def map_int():
        return [int(x) for x in Scanner.string().split()]

    @staticmethod
    def string_list(n):
        return [input() for i in range(n)]

    @staticmethod
    def int_list_list(n):
        return [Scanner.map_int() for i in range(n)]

    @staticmethod
    def int_cols_list(n):
        return [int(input()) for i in range(n)]


class Math():
    @staticmethod
    def gcd(a, b):
        if b == 0:
            return a
        return Math.gcd(b, a % b)

    @staticmethod
    def lcm(a, b):
        return (a * b) // Math.gcd(a, b)

    @staticmethod
    def roundUp(a, b):
        return -(-a // b)

    @staticmethod
    def toUpperMultiple(a, x):
        return Math.roundUp(a, x) * x

    @staticmethod
    def toLowerMultiple(a, x):
        return (a // x) * x

    @staticmethod
    def nearPow2(n):
        if n <= 0:
            return 0
        if n & (n - 1) == 0:
            return n
        ret = 1
        while(n > 0):
            ret <<= 1
            n >>= 1
        return ret

    @staticmethod
    def sign(n):
        if n == 0:
            return 0
        if n < 0:
            return -1
        return 1

    @staticmethod
    def isPrime(n):
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        d = int(n ** 0.5) + 1
        for i in range(3, d + 1, 2):
            if n % i == 0:
                return False
        return True


class PriorityQueue:
    def __init__(self, l=[]):
        self.__q = l
        heapq.heapify(self.__q)
        return

    def push(self, n):
        heapq.heappush(self.__q, n)
        return

    def pop(self):
        return heapq.heappop(self.__q)


MOD = int(1e09) + 7
INF = int(1e15)


def calc(N):
    return sum(int(x) for x in str(N))


def main():
    # sys.stdin = open("sample.txt")
    S = Scanner.string()
    def main():
        # sys.stdin = open("sample.txt")
        S = Scanner.string()
        n = len(S)
        used = set(S)

        # Try to extend the word by adding one character
        # The smallest character not in S that is greater than the last character
        # But actually, we can add any character not in S, and the smallest such word
        # would be S + the smallest letter not in S
        # However, consider: if S = "ab", then "ab" + "c" = "abc" is valid, but also "ac" is valid and smaller than "abc"
        # So we need to consider: 
        # 1. Try to append the smallest letter not in S -> S + min(letters not in S)
        # 2. Try to modify the last character: find the smallest letter greater than last char that's not in S[:-1]
        # 3. If not possible, try second last, etc.

        # Better approach: 
        # Since the words are in lexicographical order and all letters distinct,
        # we can generate the next word by:
        # - Starting from the end, try to find the rightmost position where we can increase the character
        #   while keeping the prefix up to that position and then filling the rest with the smallest possible distinct letters.

        # Steps:
        # 1. Try to find the next word by:
        #    a) For position i from n-1 down to 0:
        #       - Consider the prefix S[:i] (if i==0, empty prefix)
        #       - Find the smallest character c such that c > S[i] and c not in S[:i]
        #       - If found, then the word is S[:i] + c + (smallest letters not in S[:i] + {c} in order)
        #    b) If no such position exists, return -1

        # But note: the next word might be shorter? No, because if we have a word of length k, 
        # the next word could be longer (like "ab" -> "abc") or same length (like "ab" -> "ac") or even shorter? 
        # Actually, no: lexicographical order: "ab" < "abc" < "ac" < "ad" ... 
        # But wait: "ab" < "ac" because at position 1, 'c' > 'b', and "abc" is "ab" + "c", which is lexicographically 
        # greater than "ab" but less than "ac" because "ab" is prefix of "abc", and "ab" < "ac" (since 'b' < 'c').
        # So "abc" comes before "ac". Therefore, the next word after "ab" is "abc", not "ac".

        # Therefore, the next word is either:
        # - S + the smallest letter not in S (if exists)
        # - Or, if we cannot extend, then we need to find the next word of the same length or longer? 
        #   Actually, the next word must be longer or same length? But same length: we can only change the last character 
        #   if there's a larger character available that's not used. But if we change an earlier character, the word might 
        #   become shorter? No, the length is fixed for same-length words.

        # However, note: the dictionary contains all diverse words in lex order. 
        # So the order is: 
        # "a", "ab", "abc", "abcd", ... , "z", "ba", "bac", ... 
        # But wait: "a" < "ab" < "abc" < ... < "ab...z" < "b" < "ba" < "bac" ... 
        # Actually, no: lexicographical order: 
        # "a" < "ab" because "a" is prefix of "ab", so "a" < "ab". 
        # Then "ab" < "abc", etc. 
        # Then after all words starting with "a", we have words starting with "b", but note: 
        # "ab" < "b" because at first character: 'a' < 'b', so "ab" < "b". 
        # So the order is: 
        # "a", "ab", "abc", ..., "ab...z", "b", "ba", "bac", ... 
        # But wait: "ab" < "b" is true, but "abc" < "b" is also true because "a" < "b". 
        # So all words starting with 'a' come before words starting with 'b'. 
        # Therefore, the next word after "ab" is "abc", and after "ab...z" (the longest word starting with 'a') 
        # the next word is "b", then "ba", then "bac", etc.

        # How to generate the next word?
        # We can consider:
        # Option 1: Append the smallest letter not in S. This gives S + c, which is diverse and lexicographically 
        #           larger than S (since S is prefix) and is the smallest possible extension.
        # Option 2: If we cannot extend (but we always can extend unless S has all 26 letters), then we need to 
        #           find the next word by increasing a character at some position and then minimizing the suffix.

        # However, note: S + min(letters not in S) is always a candidate. But is it the smallest?
        # Consider: S = "ab", letters not in S: {'c','d',...,'z'}, so min is 'c', so candidate = "abc".
        # Is there a word between "ab" and "abc"? 
        # Words starting with "ab" and then more letters: only "abc", "abcd", etc. 
        # Words starting with "ab" and then a letter? But "ab" is length 2, and any word of length 2 starting with "ab" 
        # must be "ab" itself (since distinct letters, so no other letter for third position in length 2). 
        # Words of length 2: "ab", then "ac", "ad", ... but "ac" is greater than "abc"? 
        # Compare "abc" and "ac": 
        #   first char: 'a' == 'a'
        #   second char: 'b' < 'c', so "abc" < "ac". 
        # So "abc" is smaller than "ac". 
        # Therefore, the smallest word greater than "ab" is "abc".

        # Another example: S = "ac"
        # Candidates:
        #   Option 1: "ac" + min(letters not in "ac") = "ac" + 'b' -> "acb"
        #   Option 2: change last character: after 'c', the next letter not in "a" is 'd', so "ad"
        #   Now compare "acb" and "ad": 
        #       "acb" vs "ad": 
        #           first char: 'a' == 'a'
        #           second char: 'c' == 'c'
        #           third char: 'b' vs 'd' -> 'b' < 'd', so "acb" < "ad"
        #   So "acb" is the next.

        # But wait: is "acb" valid? Yes, distinct letters: a, c, b.

        # However, what about "ad"? It's length 2, and "acb" is length 3. And "acb" < "ad" because at third character? 
        # Actually, no: when comparing "acb" and "ad", we compare:
        #   a vs a -> equal
        #   c vs d -> c < d, so "acb" < "ad" is false? Actually, no: 
        #   We compare character by character until a difference. 
        #   First character: 'a' == 'a'
        #   Second character: 'c' vs 'd' -> 'c' < 'd', so "acb" < "ad" is true? 
        #   But wait: "acb" has three characters and "ad" has two. 
        #   Lexicographical order: if one string is a prefix of the other, the prefix is smaller. 
        #   But "ac" is a prefix of "acb", and "ac" is not a prefix of "ad". 
        #   Actually, "ad" is not a prefix of "acb", and "acb" is not a prefix of "ad". 
        #   So we compare the second character: 'c' vs 'd' -> 'c' < 'd', so "acb" < "ad". 
        #   Therefore, "acb" is smaller than "ad".

        # So the candidate from extending is "acb", and that is the smallest.

        # But consider S = "ay" (assuming 'y' is the second last letter). 
        # Letters not in "ay": all except 'a','y'. 
        # Option 1: "ay" + 'b' -> "ayb"
        # Option 2: change last character: after 'y', the next letter not in "a" is 'z', so
    return


if __name__ == "__main__":
    main()
