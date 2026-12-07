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
        ...
    elif inst[key][-2] == 'from':
        dif_x, dif_y, = inst[key][1].split(',')
        dif_x, dif_y = int(dif_x), int(dif_y)
        parent = inst[key][-1]
        parent_x, parent_y = find_cords(parent)
        inst[parent] = (parent_x, parent_y)
        inst[key] = (parent_x + dif_x, parent_y + dif_y)
    else:
        parent_1, parent_2 = inst[key][2], inst[key][4]
        inst[parent_1] = find_cords(parent_1)
        parent_1_x, parent_1_y = inst[parent_1]
        inst[parent_2] = find_cords(parent_2)
        parent_2_x, parent_2_y = inst[parent_2]
        inst[key] = ((parent_1_x + parent_2_x) // 2, (parent_1_y + parent_2_y) // 2)
    return inst[key]


find_cords('X')
print(inst['X'])