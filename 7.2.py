import os
from fractions import Fraction

"""
I honestly tried to solve it by hand, but after looking at the work I’d done 40 minutes later,
I realized I wouldn’t get very far that way - and I’m not clever enough to program a system that uses Gaussian elimination to find the solution.
I’m glad I figured out how to arrive at the answer, but I’m not happy that I lack the skills needed to solve problems like this quickly.
"""

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)


def subtract(row, value
             , other, other_value, factor):
    for name, coefficient in other.items():
        row[name] = row.get(name, 0) - factor * coefficient
        if row[name] == 0:
            del row[name]
    return tuple(a - factor * b for a, b in zip(value, other_value))


def find_coordinates(file_path, target="X"):
    basis = {}

    with open(file_path, encoding="utf-8") as file:
        for line in file:
            parts = line.split()
            if not parts:
                continue

            name = parts[0]
            row = {}

            def add(name, coefficient):
                row[name] = (row.get(name, Fraction(0)) + coefficient)

            if parts[2] == "at":
                add(name, 1)
                value = tuple(map(Fraction, parts[3].split(",")))
            elif parts[2] == "between":
                add(name, 2)
                add(parts[3], -1)
                add(parts[5], -1)
                value = (Fraction(0), Fraction(0))
            else:
                add(name, 1)
                add(parts[4], -1)
                value = tuple(map(Fraction, parts[2].split(",")))

            row = {k: v for k, v in row.items() if v != 0}

            while row:
                pivot = min(row)
                factor = row[pivot]
                if pivot not in basis:
                    basis[pivot] = ({k: v / factor for k, v in row.items()}, tuple(v / factor for v in value),)
                    break
                other, other_value = basis[pivot]
                value = subtract(row, value, other, other_value, factor)

    row = {target: Fraction(1)}
    value = (Fraction(0), Fraction(0))
    while row:
        pivot = min(row)
        other, other_value = basis[pivot]
        value = subtract(row, value, other, other_value, row[pivot])
    return -value[0], -value[1]

x, y = find_coordinates(file_path, "X")
print(f"X = ({x}, {y})")
