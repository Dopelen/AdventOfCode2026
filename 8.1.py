import os

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)

with open(file_path, "r", encoding="utf-8") as file:
    seed = file.readline().strip().split(': ')[1]
    start = int(file.readline().strip().split(': ')[1])
    length = int(file.readline().strip().split(': ')[1])

current_s = seed
step = 0
while len(current_s) < start + length:
    current_s += current_s[step: 2 * step + 1][::-1]
    step += 1

print(current_s[start - 1:start + length - 1])