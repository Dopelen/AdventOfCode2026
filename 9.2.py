import os

"""
I thought it couldn’t possibly get any more tedious than the first part - boy, was I wrong. 
For the second part, I even used an AI to help solve it, and it still took an astronomical amount of time.
"""

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_path = os.path.join(desktop, "input.txt")

grid = []
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        grid.append(list(line.strip()))

rows, cols = len(grid), len(grid[0])

parts = {('l', 'r'): '-', ('t', 'b'): '|', ('t', 'l'): 'J',
         ('t', 'r'): 'L', ('b', 'l'): '7', ('b', 'r'): 'F'}
cost = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.': 0, '#': 0}

shape_dirs = {'|': {'t', 'b'}, '-': {'l', 'r'},
              'F': {'b', 'r'}, '7': {'b', 'l'},
              'L': {'t', 'r'}, 'J': {'t', 'l'}}

DIRS = {'t': (-1, 0), 'b': (1, 0), 'l': (0, -1), 'r': (0, 1)}
OPP = {'t': 'b', 'b': 't', 'l': 'r', 'r': 'l'}


def neighbor_looks_here(ny, nx, d):
    if ny < 0 or ny >= rows or nx < 0 or nx >= cols:
        return False
    c = grid[ny][nx]
    if c == '.' or c == '#':
        return False
    return OPP[d] in shape_dirs[c]


def cell_info(y, x):
    known = set()
    blocked = set()
    for d, (dy, dx) in DIRS.items():
        ny, nx = y + dy, x + dx
        if ny < 0 or ny >= rows or nx < 0 or nx >= cols:
            blocked.add(d); continue
        c = grid[ny][nx]
        if c == '#':
            blocked.add(d); continue
        if neighbor_looks_here(ny, nx, d):
            known.add(d)
        elif c != '.':
            blocked.add(d)
    free = {'t', 'b', 'l', 'r'} - blocked
    return known, blocked, free


def valid_options(y, x):
    known, blocked, free = cell_info(y, x)
    opts = []
    for s, ds in shape_dirs.items():
        if not known.issubset(ds): continue
        if ds & blocked: continue
        opts.append(s)
    return opts


def propagate_from(seed, changes):
    queue = list(seed)
    in_queue = set(queue)
    while queue:
        y, x = queue.pop()
        in_queue.discard((y, x))
        if grid[y][x] != '.':
            continue
        known, blocked, free = cell_info(y, x)
        key = None
        if len(known) == 2:
            key = tuple(d for d in 'tblr' if d in known)
        elif len(known) == 1 and len(free) == 2:
            key = tuple(d for d in 'tblr' if d in free)
        elif len(known) == 0 and len(free) == 2:
            key = tuple(d for d in 'tblr' if d in free)
        if key and key in parts:
            changes.append((y, x, grid[y][x]))
            grid[y][x] = parts[key]
            for d, (dy, dx) in DIRS.items():
                ny, nx = y + dy, x + dx
                if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] == '.':
                    if (ny, nx) not in in_queue:
                        queue.append((ny, nx))
                        in_queue.add((ny, nx))


def initial_seeds():
    seeds = []
    for y in range(rows):
        for x in range(cols):
            if grid[y][x] == '.':
                seeds.append((y, x))
            elif grid[y][x] not in ('#', '.'):
                for d, (dy, dx) in DIRS.items():
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] == '.':
                        seeds.append((ny, nx))
    return seeds


def local_degree_ok(y, x):
    for cy, cx in [(y, x)] + [(y + dy, x + dx) for dy, dx in DIRS.values()]:
        if not (0 <= cy < rows and 0 <= cx < cols):
            continue
        c = grid[cy][cx]
        if c in ('#', '.'):
            continue
        for d in shape_dirs[c]:
            dy, dx = DIRS[d]
            ny, nx = cy + dy, cx + dx
            if ny < 0 or ny >= rows or nx < 0 or nx >= cols:
                return False
            nc = grid[ny][nx]
            if nc == '#':
                return False
            if nc == '.':
                known, blocked, free = cell_info(ny, nx)
                if OPP[d] in blocked:
                    return False
                continue
            if OPP[d] not in shape_dirs[nc]:
                return False
    return True


class DSU:
    def __init__(self, n):
        self.p = list(range(n)); self.sz = [1] * n
    def find(self, a):
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]; a = self.p[a]
        return a
    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b: return False
        if self.sz[a] < self.sz[b]: a, b = b, a
        self.p[b] = a; self.sz[a] += self.sz[b]
        return True


def no_premature_cycle():
    cells = [(y, x) for y in range(rows) for x in range(cols)
             if grid[y][x] not in ('#', '.')]
    if not cells: return True
    id_of = {c: i for i, c in enumerate(cells)}
    dsu = DSU(len(cells))
    cycle_found = False
    for (y, x), i in id_of.items():
        for d in shape_dirs[grid[y][x]]:
            dy, dx = DIRS[d]
            ny, nx = y + dy, x + dx
            if (ny, nx) not in id_of: continue
            j = id_of[(ny, nx)]
            if i < j:
                if not dsu.union(i, j):
                    cycle_found = True
    if not cycle_found:
        return True
    for y in range(rows):
        for x in range(cols):
            if grid[y][x] != '.': continue
            known, blocked, free = cell_info(y, x)
            for d in free:
                dy, dx = DIRS[d]
                ny, nx = y + dy, x + dx
                if (ny, nx) in id_of:
                    return False
    return True


def is_single_loop(g):
    cells = [(y, x) for y in range(rows) for x in range(cols)
             if g[y][x] not in ('#', '.')]
    if not cells: return False
    id_of = {c: i for i, c in enumerate(cells)}
    dsu = DSU(len(cells)); edges = 0
    for (y, x), i in id_of.items():
        for d in shape_dirs[g[y][x]]:
            dy, dx = DIRS[d]
            ny, nx = y + dy, x + dx
            if (ny, nx) not in id_of: return False
            j = id_of[(ny, nx)]
            if i < j:
                dsu.union(i, j)
                edges += 1
    root = dsu.find(0)
    if any(dsu.find(i) != root for i in range(len(cells))): return False
    return edges == len(cells)


def undo(changes, mark):
    for i in range(len(changes) - 1, mark - 1, -1):
        y, x, old = changes[i]
        grid[y][x] = old
    del changes[mark:]


def solve(changes):
    mark = len(changes)
    best = None
    for y in range(rows):
        for x in range(cols):
            if grid[y][x] != '.': continue
            opts = valid_options(y, x)
            if not opts:
                undo(changes, mark)
                return False
            if best is None or len(opts) < len(best[2]):
                best = (y, x, opts)
                if len(opts) == 1:
                    break

    if best is None:
        ok = is_single_loop(grid)
        if not ok:
            undo(changes, mark)
        return ok

    y, x, opts = best
    known, _, _ = cell_info(y, x)
    opts.sort(key=lambda s: len(shape_dirs[s] & known), reverse=True)

    for shape in opts:
        changes.append((y, x, '.'))
        grid[y][x] = shape
        if local_degree_ok(y, x):
            seeds = [(y + dy, x + dx) for dy, dx in DIRS.values()
                     if 0 <= y + dy < rows and 0 <= x + dx < cols]
            propagate_from(seeds, changes)
            if no_premature_cycle() and solve(changes):
                return True
        undo(changes, mark)

    return False


grid[0][0] = parts[('b', 'r')]
grid[rows - 1][0] = parts[('t', 'r')]
grid[0][cols - 1] = parts[('b', 'l')]
grid[rows - 1][cols - 1] = parts[('t', 'l')]

changes = []
propagate_from(initial_seeds(), changes)

ok = solve(changes)
print(sum(cost[grid[y_][x_]] * (1 + y_ + x_ * 1000)
          for y_ in range(rows) for x_ in range(cols)))