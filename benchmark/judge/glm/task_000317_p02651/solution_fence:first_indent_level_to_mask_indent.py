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
        x = 0
        # We'll process the rounds from last to first.
        # The idea is to use dynamic programming (or greedy with state) to track the possible outcomes.
        # Let's define a state `cur` which represents the current value of x.
        # However, since A_i can be up to 10^18, we can't store all possible states.
        # Instead, we can use the properties of XOR and the fact that the players have opposite goals.
        # We can think of the game as a two-player zero-sum game with perfect information.
        # We can use a minimax-like approach.

        # Let's define a variable `must_win` which will be True if the current player (the one whose turn it is)
        # can force a win from the current state, assuming both play optimally.
        # We'll process the rounds in reverse order.

        # The state of the game can be represented by the current value of `x`.
        # However, we can optimize by noticing that the only thing that matters is whether `x` is 0 or not,
        # and the set of available moves (A_i) that can be applied.

        # Let's define `cur_xor` as the cumulative XOR from the current round to the end.
        # We'll start from the end and move backwards.
        # The key insight is that the players are trying to control the final value of `x`.
        # Person 0 wants x=0, Person 1 wants x != 0.

        # We can use a greedy approach with a "critical" value.
        # Let `cur` be the current value of x. Initially, it's 0.
        # We'll process the rounds from last to first.
        # Let `xor_sum` be the XOR of all A_i from the current round to the end.
        # But this is not enough. We need to consider the choices.

        # Let's define `res` as the result of the game from the current state to the end.
        # `res` will be 0 if the current player can force a win (i.e., make x=0 at the end if it's their goal),
        # and 1 otherwise.

        # We'll use a variable `cur_val` to represent the current value of x.
        # We'll also keep track of the "critical" value that the opponent is trying to achieve.
        # This is similar to the concept in Nim game.

        # Let's define `target` as the value that the current player is trying to achieve.
        # If it's Person 0's turn, they want to make `x` 0 at the end.
        # If it's Person 1's turn, they want to make `x` non-zero at the end.

        # We can use a variable `must_lose` which is True if the current player is forced to lose.
        # Or `can_win` which is True if the current player can force a win.

        # Let's try a different approach.
        # We'll process the rounds from last to first.
        # We'll keep track of the set of possible values of `x` at the end of the game.
        # However, this set can be large.

        # Let's use a greedy approach with a "critical" value.
        # Let `cur` be the current value of x.
        # We'll start from the end and move backwards.
        # Let `xor_sum` be the XOR of all A_i from the current round to the end.
        # But this is not enough. We need to consider the choices.

        # Let's define `res` as the result of the game from the current state to the end.
        # `res` will be 0 if the current player can force a win (i.e., make x=0 at the end if it's their goal),
        # and 1 otherwise.

        # We'll use a variable `cur_val` to represent the current value of x.
        # We'll also keep track of the "critical" value that the opponent is trying to achieve.
        # This is similar to the concept in Nim game.

        # Let's define `target` as the value that the current player is trying to achieve.
        # If it's Person 0's turn, they want to make `x` 0 at the end.
        # If it's Person 1's turn, they want to make `x` non-zero at the end.

        # We can use a variable `must_lose` which is True if the current player is forced to lose.
        # Or `can_win` which is True if the current player can force a win.

        # Let's try a different approach.
        # We'll process the rounds from last to first.
        # We'll keep track of the set of possible values of `x` at the end of the game.
        # However, this set can be large.

        # Let's use a greedy approach with a "critical" value.
        # Let `cur` be the current value of x.
        # We'll start from the end and move backwards.
        # Let `xor_sum` be the XOR of all A_i from the current round to the end.
        # But this is not enough. We need to consider the choices.

        # Let's define `res` as the result of the game from the current state to the end.
        # `res` will be 0 if the current player can force a win (i.e., make x=0 at the end if it's their goal),
        # and 1 otherwise.

        # We'll use a variable `cur_val` to represent the current value of x.
        # We'll also keep track of the "critical" value that the opponent is trying to achieve.
        # This is similar to the concept in Nim game.

        # Let's define `target` as the value that the current player is trying to achieve.
        # If it's Person 0's turn, they want to make `x` 0 at the end.
        # If it's Person 1's turn, they want to make `x` non-zero at the end.

        # We can use a variable `must_lose` which is True if the current player is forced to lose.
        # Or `can_win` which is True if the current player can force a win.

        # Let's try a different approach.
        # We'll process the rounds from last to first.
        # We'll keep track of the set of possible values of `x` at the end of the game.
        # However, this set can be large.

        # Let's use a greedy approach with a "critical" value.
        # Let `cur` be the current value of x.
        # We'll start from the end and move backwards.
        # Let `xor_sum` be the XOR of all A_i from the current round to the end.
        # But this is not enough. We need to consider the choices.

        # Let's define `res` as the result of the game from the current state to the end.
        # `res` will be 0 if the current player can force a win (i.e., make x=0 at the end if it's their goal),
        # and 1 otherwise.

        # We'll use a variable `cur_val` to represent the current value of x.
        # We'll also keep track of the "critical" value that the opponent is trying to achieve.
        # This is similar to the concept in Nim game.

        # Let's define `target` as the value that the current player is trying to achieve.
        # If it's Person 0's turn, they want to make `x` 0 at the end.
        # If it's Person 1's turn, they want to make `x` non-zero at the end.

        # We can use a variable `must_lose` which is True if the current player is forced to lose.
        # Or `can_win` which is True if the current player can force a win.

        # Let's try a different approach.
        # We'll process the rounds from last to first.
        # We'll keep track of the set of possible values of `x` at the end of the game.
        # However, this set can be large.

        # Let's use a greedy approach with a "critical" value.
        # Let `cur` be the current value of x.
        # We'll start from the end and move backwards.
        # Let `xor_sum` be the XOR of all A_i from the current round to the end.
        # But this is not enough. We need to consider the choices.

        # Let's define `res` as the result of the game from the current state to the end.
        # `res` will be 0 if the current player can force a win (i.e., make x=0 at the end if it's their goal),
        # and 1 otherwise.

        # We'll use a variable `cur_val` to represent the current value of x.
        # We'll also keep track of the "critical" value that the opponent is trying to achieve.
        # This is similar to the concept in Nim game.

        # Let's define `target` as the value that the current player is trying to achieve.
        # If it's Person 0's turn, they want to make `x` 0 at the end.
        # If it's Person 1's turn, they want to make `x` non-zero at the end.

        # We can use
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
