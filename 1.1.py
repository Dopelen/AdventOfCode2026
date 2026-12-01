import math
import os
from collections import Counter

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)

answer = 0
counter = Counter()

with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        counter[line] += 1

print(math.prod(int(id) for id, _ in counter.most_common(3)))