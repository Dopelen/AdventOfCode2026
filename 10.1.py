import math
import os
from heapq import heappop, heappush

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)

all_results = []
inputs = []
d = {(-1, 0), (0, 1), (1, 0), (0, -1)}

with open(file_path, "r", encoding="utf-8") as file:
    grid = []
    for line in file:
        if line == '\n':
            inputs.append(grid)
            grid = []
        else:
            grid.append(list(line.strip()))


def calculate_instructions(matrix: list[list[str]]) -> int:
    rows, cols = len(matrix), len(matrix[0])
    robots = [(y, x) for y in range(rows) for x in range(cols) if matrix[y][x] == '@']
    times = []
    for _y, _x in robots:
        visited = set()
        heap = [(0, _y, _x)]
        while heap:
            cur_cost, y, x = heappop(heap)
            visited.add((y, x))
            if matrix[y][x] == 'S':
                times.append(cur_cost)
                break
            for dy, dx in d:
                ny, nx = y + dy, x + dx
                if (0 <= ny < rows) and (0 <= nx < cols) and ((ny, nx) not in visited) and matrix[ny][nx] in ['.', 'S']:
                    heappush(heap, (cur_cost + 1, ny, nx))
    print(f'{times=}')
    return sum(times)


for region in inputs:
    all_results.append(calculate_instructions(region))

print(f'{math.prod(all_results)=}')
