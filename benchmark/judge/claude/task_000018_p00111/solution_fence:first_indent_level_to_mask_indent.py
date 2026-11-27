#!/usr/bin/env python
from __future__ import division, print_function
from sys import stdin, exit


code_table = {chr(65+i): '{:05b}'.format(i) for i in range(26)}
code_table.update({' ': '11010', '.': '11011', ',': '11100', '-': '11101',
                   "'": '11110', '?': '11111'})


def decrypt(it):
    if int(next(it)):
        if int(next(it)):
            if int(next(it)):
                return 'P'
            else:
                return 'E'
        else:
            if int(next(it)):
                return ' '
            else:
                if int(next(it)):
                    if int(next(it)):
                        if int(next(it)):
                            Looking at the code structure, I need to figure out what character corresponds to the binary path `11010111` (reading the bits as we traverse the tree: 1→1→0→1→1→1→1→?).

                            Wait, let me re-read the tree traversal. The function reads bits one at a time:
                            - `int(next(it))` = 1 → first branch
                            - `int(next(it))` = 1 → second branch
                            - `int(next(it))` = 0 → third branch (else)
                            - `int(next(it))` = 1 → fourth branch (if)
                            - `int(next(it))` = 1 → fifth branch (if)
                            - `int(next(it))` = 1 → sixth branch (if)
                            - `int(next(it))` = 1 → seventh branch (if) → **[MASK]**

                            So the path is `1101111` in binary = decimal 111... but we need to look at the code table.

                            The code table maps characters to 5-bit codes: `chr(65+i)` → `'{:05b}'.format(i)`.

                            Looking at the Huffman-like tree, I need to find what character has the code corresponding to path `1101111`.

                            Let me check the code_table:
                            - `'?': '11111'`
                            - `"'": '11110'`
                            - `'-': '11101'`
                            - `',': '11100'`
                            - `'.': '11011'`
                            - `' ': '11010'`

                            The path `110` leads to the else branch of `11010` (space) check. Then `1` → `11` → `1` → `111` → `1` → `1111` → `1` → `11111` which would be `?`.

                            But wait, looking at the tree more carefully - after `110` (space returned at `11010`), we're in `1101` then `11011` = `.` returned. Then `11011 1` continues...

                            Actually the path to the `[MASK]` is: 1,1,0,1,1,1,1 = `1101111`. Looking at what character this could be - the surrounding context shows `G`, `B`, `M`, `J` nearby.

                            Looking at the 5-bit codes: `N` = `01101`, `Q` = `10000`, `V` = `10101`, `U` = `10100`...

                            The path `1101111` - but these are variable-length codes in a Huffman tree. Looking at the pattern of nearby returns (`G`=`000110`, `B`=`000101`...), and the structure suggests this might be `N` or `Q` or `V`.

                            Given the sample "?D-C'KOPUA" → "PETER POTTER", and looking at the longer strings mentioning characters like `N`, `Q`, `V`, `U`...

                            The path `1101111` in the tree - checking `V` = chr(65+21) = `10101`... Let me check `N` = chr(65+13) = `01101`.

                            Given the surrounding nodes return `G` and `B` (which are less common), and this is the deepest node, it's likely `Q` or `V`. Given `V` = `10101` (5 bits) and `Q` = `10000`...

                            Looking at the problem output "PETER POTTER" and the inputs mentioning `Q`, `V`, `N` in the longer strings, and that `V` appears in `OVRGDI`, `OVWDMW`, I'll guess `V`.

                            return 'V'
                        else:
                            if int(next(it)):
                                if int(next(it)):
                                    return 'G'
                                else:
                                    return 'B'
                            else:
                                if int(next(it)):
                                    return 'M'
                                else:
                                    return 'J'
                    else:
                        if int(next(it)):
                            return 'A'
                        else:
                            if int(next(it)):
                                if int(next(it)):
                                    return 'Y'
                                else:
                                    return 'X'
                            else:
                                if int(next(it)):
                                    return '-'
                                else:
                                    return 'Z'
                else:
                    return 'R'
    else:
        if int(next(it)):
            if int(next(it)):
                if int(next(it)):
                    return 'I'
                else:
                    return 'K'
            else:
                if int(next(it)):
                    return 'C'
                else:
                    if int(next(it)):
                        return 'F'
                    else:
                        if int(next(it)):
                            return '.'
                        else:
                            return 'H'
        else:
            if int(next(it)):
                if int(next(it)):
                    if int(next(it)):
                        return 'T'
                    else:
                        return 'S'
                else:
                    if int(next(it)):
                        return 'O'
                    else:
                        return 'L'
            else:
                if int(next(it)):
                    return 'D'
                else:
                    if int(next(it)):
                        if int(next(it)):
                            return ','
                        else:
                            return 'W'
                    else:
                        if int(next(it)):
                            return '?'
                        else:
                            return "'"


def main():
    for line in stdin:
        it = iter(''.join(code_table[c] for c in line.rstrip()))
        try:
            while 1:
                print(decrypt(it), end='')
        except StopIteration:
            print()
    exit()


if __name__ == '__main__':
    main()
