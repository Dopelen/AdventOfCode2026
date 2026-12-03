import os

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)

grid = []
answer = 0

with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        grid.append(list(line.strip()))

rows, cols = len(grid), len(grid[0])
for y in range(rows - 1):
    for x in range(cols - 1):
        if grid[y][x] != '#':
            continue
        for side in range(min(rows - y - 1, cols - x - 1), 0, -1):
            answer += (grid[y][x + side] == '#' and
                       grid[y + side][x] == '#' and
                       grid[y + side][x + side] == '#')

print(answer)