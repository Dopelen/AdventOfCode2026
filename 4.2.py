import os

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)

answer = 0


def check_substring(sub_len):
    for substring_idx in range(0, sub_len):
        one_symbol = None
        for shift in range(substring_idx, size, sub_len):
            if code[shift] == '?':
                continue
            else:
                if not one_symbol:
                    one_symbol = code[shift]
                elif one_symbol != code[shift]:
                    return False
    return True


# Well... Initial solution also work here
with open(file_path, "r", encoding="utf-8") as file:
    code = "".join(file.readlines()).replace('\n', '')
    size = len(code)
    for substring_len in range(1, size + 1):
        if check_substring(substring_len):
            answer += substring_len
            break

print(answer)
