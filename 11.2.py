"""
Once again, a problem that’s beyond my grasp.
We need to do the exact opposite - reverse the instructions and then work through them from the bottom up.

The issue is that there’s an infinite number of operations;
instead of using specific values, we need to work with functions and their intersections.
How do you code that?
I have no idea - ask some high school programming graduates.

When you break it down, it’s quite manageable:
we keep track of the segments at the input,
and each condition results in a shift or a reflection of a segment
we apply these transformations and pass them along to the next stage of verification.
"""

import os

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_name = "input.txt"
file_path = os.path.join(desktop, file_name)

instructions = []
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        instructions.append(line.strip()[6:])


def parse_expr(expr):
    e = expr.replace(' ', '')
    if e == 'acc':
        return (1, 0)
    if e.startswith('acc+'):
        return (1, int(e[4:]))
    if e.startswith('acc-'):
        return (1, -int(e[4:]))
    return (-1, int(e.split('-acc')[0]))


parsed = []
for inst in instructions:
    if ' if ' in inst:
        expr, cond = inst.split(' if ', 1)
        cmp_op = '<' if '<' in cond else '>'
        c = int(cond.split(cmp_op)[1])
        parsed.append((parse_expr(expr), cmp_op, c))
    else:
        parsed.append((parse_expr(inst), None, None))


def merge(intervals):
    if not intervals:
        return []
    intervals.sort()
    out = [list(intervals[0])]
    for a, b in intervals[1:]:
        if a <= out[-1][1] + 1:
            if b > out[-1][1]:
                out[-1][1] = b
        else:
            out.append([a, b])
    return [(a, b) for a, b in out]


cur = [(2026, 2026)]

for i, (op, cmp_op, c) in enumerate(reversed(parsed)):
    s, d = op
    if cmp_op is None:
        new = []
        for a, b in cur:
            if s == 1:
                new.append((a - d, b - d))
            else:
                new.append((d - b, d - a))
        cur = merge(new)
    else:
        new = []
        for a, b in cur:
            if s == 1:
                x1, x2 = a - d, b - d
            else:
                x1, x2 = d - b, d - a
            if cmp_op == '<':
                x1c, x2c = x1, min(x2, c - 1)
            else:
                x1c, x2c = max(x1, c + 1), x2
            if x1c <= x2c:
                new.append((x1c, x2c))
            if cmp_op == '<':
                y1, y2 = max(a, c), b
            else:
                y1, y2 = a, min(b, c)
            if y1 <= y2:
                new.append((y1, y2))
        cur = merge(new)

print(f"Ответ: {sum(b - a + 1 for a, b in cur)}")
