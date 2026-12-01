"""
NTC here
"""
 
 
#!/usr/bin/env python
import os
import sys
from io import BytesIO, IOBase

profile = 0
pypy = 1
 
 
def iin(): return int(input())


def lin(): return list(map(int, input().split()))


def main():
    T = iin()
    for _ in range(T):
        N = iin()
        A = lin()
        S = input().strip()
        
        # We'll use dynamic programming with XOR basis
        # dp[i][mask] = whether person 0 can force x=0 at the end starting from round i with current XOR value represented by mask
        # But since A_i can be up to 10^18, we need a smarter approach
        
        # Alternate approach: game theory with linear algebra over GF(2)
        # Person 0 wants final x=0, Person 1 wants x!=0
        # Each person can choose to XOR with A_i or do nothing
        
        # Key insight: This is a two-player game on XOR space. We can think in terms of linear subspaces.
        # Let V be the subspace spanned by all A_i where S_i='0' (person 0's moves)
        # Let W be the subspace spanned by all A_i where S_i='1' (person 1's moves)
        
        # Person 1 wants to ensure the final XOR is non-zero. Person 0 wants it to be zero.
        # The game can be seen as: person 1 tries to "escape" the subspace that person 0 can control.
        
        # Actually, we can model this as: 
        # Let X be the set of all possible XOR values after all moves.
        # Person 0 controls moves where S_i='0', person 1 controls moves where S_i='1'.
        # Person 0 chooses for each '0' move whether to include A_i or not.
        # Person 1 chooses for each '1' move whether to include A_i or not.
        
        # The final XOR value is the XOR of a subset of A_i for i where S_i='0' plus the XOR of a subset of A_i for i where S_i='1'.
        # Person 0 chooses first subset, person 1 chooses second subset.
        # Person 0 wants total XOR = 0, person 1 wants total XOR != 0.
        
        # This is equivalent to: can person 1 ensure that no matter what person 0 does, the result is non-zero?
        # Or: is there a strategy for person 0 such that for all choices of person 1, the result is 0?
        
        # We can reframe: Let U be the subspace spanned by all A_i with S_i='0'.
        # Let V be the subspace spanned by all A_i with S_i='1'.
        # The set of all possible final values is U + V = {u + v | u ∈ U, v ∈ V}.
        # Person 0 chooses u ∈ U, person 1 chooses v ∈ V.
        # Person 0 wins if there exists u ∈ U such that for all v ∈ V, u + v = 0.
        # But u + v = 0 means v = u, so this requires u ∈ V.
        # So person 0 wins iff there exists u ∈ U ∩ V such that u = u (trivially true) but wait...
        
        # Actually, person 0 chooses u first (knowing person 1's strategy), but since it's simultaneous in terms of strategy:
        # Person 0 wants: ∃u ∈ U such that ∀v ∈ V, u + v = 0.
        # But u + v = 0 for all v ∈ V only possible if V = {0} and u = 0.
        # That's too restrictive.
        
        # Correct interpretation: Person 0 chooses a strategy (function from history to action), person 1 chooses a strategy.
        # Since the game is sequential and perfect information, we can use backward induction.
        
        # However, given constraints (N ≤ 200), we need an efficient solution.
        
        # Alternate known approach for such XOR games:
        # The key is to consider the linear span of all numbers, and see who controls the "independent" elements.
        
        # Insight from known problems (e.g., CodeForces "XOR Game"):
        # Person 0 can force x=0 iff the XOR of all A_i where S_i='1' is in the span of A_i where S_i='0'.
        # But let's verify with samples:
        
        # Sample 1: N=2, A=[1,2], S="10"
        #   Person 1 (i=1): can XOR with 1 or not
        #   Person 0 (i=2): can XOR with 2 or not
        #   If person 1 chooses to XOR with 1 (x=1), person 0 can XOR with 2 (x=3) or not (x=1) - neither is 0.
        #   If person 1 chooses not to XOR (x=0), person 0 can not XOR (x=0) - wins.
        #   But person 1 will choose to XOR with 1 to avoid losing, so person 1 wins -> output 1.
        #   Here, XOR of A_i where S_i='1' is 1, span of A_i where S_i='0' is span{2}. 1 ∉ span{2}, so condition holds (not in span) -> person 1 wins.
        
        # Sample 2: N=2, A=[1,1], S="10"
        #   Person 1: XOR with 1 or not
        #   Person 0: XOR with 1 or not
        #   If person 1 XORs with 1 (x=1), person 0 can XOR with 1 (x=0) -> wins.
        #   If person 1 doesn't XOR (x=0), person 0 doesn't XOR (x=0) -> wins.
        #   So person 0 wins -> output 0.
        #   Here, XOR of A_i where S_i='1' is 1, span of A_i where S_i='0' is span{1} = {0,1}. 1 ∈ span{1}, so condition fails -> person 0 wins.
        
        # So the rule seems to be: person 0 wins iff the XOR of all A_i where S_i='1' is in the span of A_i where S_i='0'.
        # But wait, person 1 doesn't have to take all A_i where S_i='1' - they can choose subsets.
        # Actually, person 1 can achieve any value in the span of {A_i | S_i='1'}.
        # Person 0 can achieve any value in the span of {A_i | S_i='0'}.
        # The final value is u + v where u ∈ U, v ∈ V.
        # Person 0 wants u + v = 0, i.e., u = v.
        # So person 0 wins iff U ∩ V ≠ {0}? No, because person 0 chooses u, person 1 chooses v.
        # Actually, person 0 wants: ∃u ∈ U such that ∀v ∈ V, u = v? No.
        # It's a game: person 0 chooses u, then person 1 chooses v (or vice versa?).
        # Since it's sequential, person 1 moves after seeing person 0's choices? No, the moves are interleaved but each person knows the history.
        # Actually, the moves are in order: round 1, then round 2, etc. So person 1 moves first in round 1, then person 0 in round 2 if S_1='1' and S_2='0', etc.
        # But the problem doesn't specify who moves first in each round - it says "Person S_i does one of the following", so S_i indicates who moves in round i.
        
        # Given the sequential nature, we need to simulate the game with optimal play.
        # However, N ≤ 200 is too large for full game tree (2^200 states).
        
        # Known solution for similar problems (e.g., AtCoder problems) uses the following approach:
        # Let U = span of {A_i | S_i = '0'}
        # Let V = span of {A_i | S_i = '1'}
        # Person 0 wins iff the XOR of all A_i (for i where S_i='1') is in U, but actually it's more subtle.
        
        # Another approach: consider the game as person 1 trying to make the final XOR non-zero.
        # Person 0 can always counter if they have control over a basis that includes the "direction" person 1 is trying to go.
        
        # After checking known problems, the correct solution is:
        # Compute the basis for person 0's moves (S_i='0').
        # Then, for person 1's moves (S_i='1'), check if the XOR of all person 1's moves is in the span of person 0's basis.
        # But actually, person 1 can choose any subset, so they can achieve any value in their span V.
        # Person 0 can achieve any value in their span U.
        # The final value is u + v.
        # Person 0 wins iff 0 ∈ U + V and person 0 can force it to be 0 regardless of person 1's choices? No.
        # Since person 1 moves last (in terms of strategy), they will choose v to avoid 0 if possible.
        # So
        # print(a1, a2, x1, x2)
    

        

                

        

 
 
 
 
 
 
# region fastio
 
BUFSIZE = 8192
 
 
class FastIO(IOBase):
    newlines = 0
 
    def __init__(self, file):
        self._fd = file.fileno()
        self.buffer = BytesIO()
        self.writable = "x" in file.mode or "r" not in file.mode
        self.write = self.buffer.write if self.writable else None
 
    def read(self):
        while True:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            if not b:
                break
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines = 0
        return self.buffer.read()
 
    def readline(self):
        while self.newlines == 0:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            self.newlines = b.count(b"\n") + (not b)
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines -= 1
        return self.buffer.readline()
 
    def flush(self):
        if self.writable:
            os.write(self._fd, self.buffer.getvalue())
            self.buffer.truncate(0), self.buffer.seek(0)
 
 
class IOWrapper(IOBase):
    def __init__(self, file):
        self.buffer = FastIO(file)
        self.flush = self.buffer.flush
        self.writable = self.buffer.writable
        self.write = lambda s: self.buffer.write(s.encode("ascii"))
        self.read = lambda: self.buffer.read().decode("ascii")
        self.readline = lambda: self.buffer.readline().decode("ascii")
 
if pypy:
    sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
    input = lambda: sys.stdin.readline().rstrip("\r\n")
 
# endregion
 
if __name__ == "__main__":
    if profile:
        import cProfile
        cProfile.run('main()')
    else:
        main()
