import os

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)

grid = []

with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        grid.append(list(line.strip()))

rows, cols = len(grid), len(grid[0])

# l - left, r - right, t - top, b - bottom
parts = {('l', 'r'): '-', ('t', 'b'): '|', ('t', 'l'): 'J', ('t', 'r'): 'L', ('b', 'l'): '7', ('b', 'r'): 'F'}
cost = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.': 0, '#': 0}


def check_grid():
    changed = False
    for y in range(rows):
        for x in range(cols):
            if grid[y][x] != '.':
                continue
            known = set()  # are obligated to go there
            blocked = set()  # can't park here

            def consider(d, ny, nx, looks_here, is_known):
                if ny < 0 or ny >= rows or nx < 0 or nx >= cols:
                    blocked.add(d);
                    return
                if grid[ny][nx] == '#':
                    blocked.add(d);
                    return
                if looks_here:
                    known.add(d)
                elif is_known:
                    blocked.add(d)

            if y > 0:
                c = grid[y - 1][x]
                consider('t', y - 1, x, c in ('|', '7', 'F'), c != '.')
            else:
                blocked.add('t')

            if y < rows - 1:
                c = grid[y + 1][x]
                consider('b', y + 1, x, c in ('|', 'J', 'L'), c != '.')
            else:
                blocked.add('b')

            if x > 0:
                c = grid[y][x - 1]
                consider('l', y, x - 1, c in ('-', 'L', 'F'), c != '.')
            else:
                blocked.add('l')

            if x < cols - 1:
                c = grid[y][x + 1]
                consider('r', y, x + 1, c in ('-', 'J', '7'), c != '.')
            else:
                blocked.add('r')

            free = {'t', 'b', 'l', 'r'} - blocked

            key = None
            if len(known) == 2:
                key = tuple(d for d in 'tblr' if d in known)
            elif len(known) == 1 and len(free) == 2:
                key = tuple(d for d in 'tblr' if d in free)
            elif len(known) == 0 and len(free) == 2:
                key = tuple(d for d in 'tblr' if d in free)

            if key and key in parts:
                grid[y][x] = parts[key]
                changed = True
    return changed


grid[0][0] = parts[('b', 'r')]
grid[rows - 1][0] = parts[('t', 'r')]
grid[0][cols - 1] = parts[('b', 'l')]
grid[rows - 1][cols - 1] = parts[('t', 'l')]
while check_grid():
    ...

print(sum(cost[grid[y_][x_]] * (1 + y_ + x_ * 1000) for y_ in range(rows) for x_ in range(cols)))
