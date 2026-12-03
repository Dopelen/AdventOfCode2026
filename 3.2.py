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

def is_tree(x, y):
    return 0 <= x < cols and 0 <= y < rows and grid[y][x] == '#'

squares = set()

for y in range(rows):
    for x in range(cols):
        if not is_tree(x, y):
            continue
        for dy in range(0, rows):
            for dx in range(-cols, cols):
                if dx == 0 and dy == 0:
                    continue
                x2, y2 = x + dx, y + dy
                x3, y3 = x - dy, y + dx
                x4, y4 = x + dx - dy, y + dy + dx
                if is_tree(x2, y2) and is_tree(x3, y3) and is_tree(x4, y4):
                    squares.add(frozenset([(x,y),(x2,y2),(x3,y3),(x4,y4)]))

print(len(squares))
