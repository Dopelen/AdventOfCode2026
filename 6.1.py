import os
from collections import defaultdict

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)

adj_list = defaultdict(set)

with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        node, neighbors = line.strip().split('-')
        node = int(node)
        neighbors = map(int, list(neighbors.split(',')))
        for neighbor in neighbors:
            adj_list[node].add(neighbor)
            adj_list[neighbor].add(node)

def peel():
    to_remove = {k for k, v in adj_list.items() if len(v) <= 3}
    if not to_remove:
        return False
    for k in to_remove:
        for n in adj_list[k]:
            adj_list[n].discard(k)
        del adj_list[k]
    return True

while len(adj_list) > 1:
    if not peel():
        break

print(list(adj_list))
