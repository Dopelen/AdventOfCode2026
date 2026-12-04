import os

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)
answer = 0


# We are interested in having at most one character along with '?' at alternating indices.
# If the input data were larger, I would also implement a cache
# to avoid re-processing sequences that have already been checked and are known to satisfy our alternation requirements.
def check_substring(sub_len):
    for substring_idx in range(0, sub_len):
        one_symbol = None
        for shift in range(substring_idx, size_line, sub_len):
            if line[shift] == '?':
                continue
            else:
                if not one_symbol:
                    one_symbol = line[shift]
                elif one_symbol != line[shift]:
                    return False
    return True


with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        size_line = len(line)
        for substring_len in range(1, size_line + 1):
            if check_substring(substring_len):
                answer += substring_len
                break

print(answer)

# you can also use one line (smaller than func but set for every substring)
# if all(len({line[i] for i in range(rem, size_line, substring_len)} - {'?'}) <= 1 for rem in range(substring_len)):
#     answer += substring_len
#     break
