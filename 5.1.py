import os

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)

all_operations = []
reachable_results = {0}


def process(cur_val: str, left: int) -> None:
    if left == 0:
        return
    for op in all_operations:
        fu, *args = op
        new_val = fu(cur_val, *args)
        reachable_results.add(int(new_val))
        process(new_val, left - 1)


def add(input: str, val: int) -> str:
    if input == '0':
        return str(val)
    result = input + str(val)
    return result


def multi(input: str, val: int) -> str:
    result = str(int(input) * val)
    return result


def divide(input: str, val: int) -> str:
    result = str(int(input) // val)
    return result


def replace(input: str, from_val: str, to_val: str) -> str:
    result = input.replace(from_val, to_val)
    return result


def octal(input: str) -> str:
    result = format(int(input), 'o')
    return result


def remove(input: str) -> str:
    if len(input) == 1:
        return '0'
    result = input[0:len(input) - 1]
    return result


def construct_operations(op: list[str]) -> None:
    for i, o in enumerate(op):
        if o.isdigit():
            all_operations[i] = (add, int(o))
        elif o.startswith('*'):
            all_operations[i] = (multi, int(o[1:]))
        elif o.startswith('/'):
            all_operations[i] = (divide, int(o[1:]))
        elif o.startswith('o'):
            all_operations[i] = (octal,)
        elif o.startswith('b'):
            all_operations[i] = (remove,)
        else:
            a, b = o.split('->')
            all_operations[i] = (replace, a, b)


with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        all_operations = [elem[1:-1] for elem in line.strip().split(' ')]

construct_operations(all_operations)
process('0', 3)

print(sum(reachable_results))
