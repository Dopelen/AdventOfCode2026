"""
I’m not very familiar with the A* algorithm, so I wasn’t able to come up with a complete solution on my own.
"""

import os
import heapq
import math
from collections import deque

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def solve_region(grid):
    rows, cols = len(grid), len(grid[0])

    robots = [(y, x) for y in range(rows) for x in range(cols) if grid[y][x] == '@']
    shelters = [(y, x) for y in range(rows) for x in range(cols) if grid[y][x] == 'S']
    if not robots:
        return 0

    # We define the compartments by performing a simple traversal, so that we know which robot should end up in which shelter.
    comp = [[-1] * cols for _ in range(rows)]
    comp_cells = []
    for y in range(rows):
        for x in range(cols):
            if grid[y][x] in '.S@' and comp[y][x] == -1:
                cid = len(comp_cells)
                q = deque([(y, x)])
                comp[y][x] = cid
                cells = [(y, x)]
                while q:
                    cy, cx = q.popleft()
                    for dy, dx in DIRS:
                        ny, nx = cy + dy, cx + dx
                        if 0 <= ny < rows and 0 <= nx < cols \
                                and grid[ny][nx] in '.S@' and comp[ny][nx] == -1:
                            comp[ny][nx] = cid
                            q.append((ny, nx))
                            cells.append((ny, nx))
                comp_cells.append(cells)

    # We pair robots with their shelters, and also create a map of transitions and cell IDs for each compartment.
    comp_robot, comp_shelter = {}, {}
    for r in robots:
        comp_robot[comp[r[0]][r[1]]] = r
    for s in shelters:
        comp_shelter[comp[s[0]][s[1]]] = s

    robot_list = [comp_robot[c] for c in sorted(comp_robot)]
    shelter_list = [comp_shelter[c] for c in sorted(comp_robot)]
    n = len(robot_list)

    trans_all, dist_all, start_all = [], [], []
    for i in range(n):
        r, s = robot_list[i], shelter_list[i]
        cid = comp[r[0]][r[1]]
        cells = comp_cells[cid]
        cell_to_idx = {c: j for j, c in enumerate(cells)}
        m = len(cells)

        trans = [[0] * 4 for _ in range(m)]
        for j, (cy, cx) in enumerate(cells):
            for d, (dy, dx) in enumerate(DIRS):
                nb = (cy + dy, cx + dx)
                trans[j][d] = cell_to_idx.get(nb, j)

        # DFS from the shelter to every reachable cell
        s_idx = cell_to_idx[s]
        dist = [-1] * m
        dist[s_idx] = 0
        q = deque([s_idx])
        while q:
            cur = q.popleft()
            for d in range(4):
                nxt = trans[cur][d]
                if dist[nxt] == -1:
                    dist[nxt] = dist[cur] + 1
                    q.append(nxt)

        trans_all.append(trans)
        dist_all.append(dist)
        start_all.append(cell_to_idx[r])

    start = tuple(start_all)

    def heuristic(state):
        return max(dist_all[i][state[i]] for i in range(n))

    def is_goal(state):
        return all(dist_all[i][state[i]] == 0 for i in range(n))

    pq = [(heuristic(start), 0, start)]
    best = {start: 0}

    while pq:
        f, g, state = heapq.heappop(pq)
        if g > best.get(state, float('inf')):
            continue
        if is_goal(state):
            return g
        for d in range(4):
            nxt = tuple(trans_all[i][state[i]][d] for i in range(n))
            ng = g + 1
            if ng < best.get(nxt, float('inf')):
                best[nxt] = ng
                heapq.heappush(pq, (ng + heuristic(nxt), ng, nxt))
    return -1


regions, grid = [], []
with open(file_path, "r", encoding="utf-8") as f:
    for line in f:
        if line.strip() == '':
            if grid:
                regions.append(grid)
                grid = []
        else:
            grid.append(list(line.rstrip('\n')))

results = []
for reg in regions:
    res = solve_region(reg)
    print("Region:", res)
    results.append(res)

print("Product:", math.prod(results))
