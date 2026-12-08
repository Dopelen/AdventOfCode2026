"""
I understood what needed to be done, but putting the function together was an absolute nightmare.
We can calculate each position recursively, because the segment from which a character is drawn is strictly defined by an arithmetic progression.
We keep reducing the string this way until the index falls within the bounds of the original string's length.

I think there was a similar problem in one of the previous years...
"""

import os
import math

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)

with open(file_path, "r", encoding="utf-8") as file:
    seed = file.readline().strip().split(': ')[1]
    start = int(file.readline().strip().split(': ')[1]) + 100000000000000
    length = int(file.readline().strip().split(': ')[1])


def char_at(seed, pos):
    size = len(seed)
    if pos < size:
        return seed[pos]
    d = pos - size
    k = math.ceil((math.sqrt(1 + 8 * d) - 1) / 2)  # k - the index of the step whose block covers pos
    while size + (k - 1) * k // 2 > pos:  # safeguard against floating-point errors
        k -= 1
    while size + k * (k + 1) // 2 <= pos:
        k += 1
    block_start = size + (k - 1) * k // 2
    j = pos - block_start  # position within block k
    return char_at(seed,
                   2 * k - 2 - j)  # Since the block is inverted, we perform a position transformation to map the position to the previous block.

def get_password(seed, start, length):
    return ''.join(char_at(seed, start + i) for i in range(length))

print(get_password(seed, start - 1, length))
