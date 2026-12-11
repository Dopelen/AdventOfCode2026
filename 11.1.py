import os

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)

# eval version
# cur_val = 2026
#
# with open(file_path, "r", encoding="utf-8") as file:
#     for line in file:
#         line = line.strip()[6:]
#         if ' if ' in line:
#             expr, cond = line.split(' if ', 1)
#             line = f"({expr}) if ({cond}) else acc"
#         cur_val = eval(line, {"acc": cur_val})
#
# print(f'{cur_val=}')


instructions = []
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        instructions.append(line.strip()[6:])

cur_val = 2026
for inst in instructions:
    if 'if' in inst:
        less_check = '<' in inst
        check_val = int(inst.split('< ')[1] if less_check else inst.split('> ')[1])
        if (cur_val >= check_val if less_check else cur_val <= check_val):
            continue
    operations = inst.split('if ')[0]
    if '+' in operations:
        term = int(next(val for val in operations.split(' + ') if val != 'acc'))
        cur_val += term
    else:
        arg_1, arg_2 = (x.strip() for x in operations.split(' - '))
        if arg_1 == 'acc':
            cur_val -= int(arg_2)
        elif arg_2 == 'acc':
            cur_val = int(arg_1) - cur_val

print(f'{cur_val=}')