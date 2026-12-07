import os
from collections import defaultdict

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)

inst = defaultdict()

with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        node, *instruction = line.strip().split(' ')
        if instruction[1] == 'at':
            instruction = tuple(int(x) for x in instruction[2].split(','))
        inst[node] = instruction


def find_cords(key):
    if isinstance(inst[key], tuple):
        return inst[key]

    if inst[key][-2] == 'from':
        dx, dy = map(int, inst[key][1].split(','))
        px, py = find_cords(inst[key][-1])
        inst[key] = (px + dx, py + dy)
    else:
        (x1, y1), (x2, y2) = find_cords(inst[key][2]), find_cords(inst[key][4])
        inst[key] = ((x1 + x2) // 2, (y1 + y2) // 2)

    return inst[key]


find_cords('SHOVEL')
print(inst['SHOVEL'])