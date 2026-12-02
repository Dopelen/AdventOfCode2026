import os
from collections import Counter

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)
answer_iter = 0
matrix = {"r": ['o', 'y', 'g', 'b', 'v', 'r'],
          "o": ['y', 'g', 'b', 'v', 'r', 'o'],
          "y": ['g', 'b', 'v', 'r', 'o', 'y'],
          "g": ['b', 'v', 'r', 'o', 'y', 'g'],
          "b": ['v', 'r', 'o', 'y', 'g', 'b'],
          "v": ['r', 'o', 'y', 'g', 'b', 'v']}

# iterative solution
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        counter = Counter(line)
        current_s = 'r'
        for _ in line:
            while matrix[current_s][-1] not in counter:
                matrix[current_s].pop()
            next_symbol = matrix[current_s][-1]
            counter[next_symbol] -= 1
            if not counter[next_symbol]:
                del counter[next_symbol]
            answer_iter += len(matrix[current_s])
            current_s = next_symbol

print(f'{answer_iter=}')


# solution with formula
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        counter = Counter(line)
        RING = ['r', 'o', 'y', 'g', 'b', 'v']
        POS = {c: i for i, c in enumerate(RING)}
        ORDER = ['r', 'v', 'b', 'g', 'y', 'o']
        def solve(cnt):
            answer_formula = 0
            prev = None
            for x in ORDER:
                # As long as the current color persists, the robot moves within it (a distance of 6).
                # Once that color ends, it selects the most distant one among the remaining options - which,
                # in this list, is always the next one.
                c = cnt.get(x, 0)
                if c == 0:
                    continue
                if prev is None:
                    answer_formula += 6 * c
                else:
                    answer_formula += (POS[x] - POS[prev]) % 6 + 6 * (c - 1)
                prev = x
            return answer_formula

print(f'{solve(counter)=}')