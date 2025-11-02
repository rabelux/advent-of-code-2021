from itertools import pairwise, compress


def is_safe(line: list[int]) -> bool:
    safe = False
    deltas = [r-l for l, r in pairwise(line)]
    for i in 1, -1:
        safe |= all(1 <= i*delta <= 3 for delta in deltas)
    return safe


matrix = []
with open(r"input/02.txt",'r') as f:
    for line in f:
        matrix.append([int(digit) for digit in line.split()])


# Part 1
pt1 = sum(is_safe(line) for line in matrix)
print(f"Part1 - Safecount: {pt1}")


# Part 2
pt2 = 0
for line in matrix:
    for i in range(len(line)):
        sel = [True] * len(line)
        sel[i] = False
        if is_safe(compress(line, sel)):
            pt2 += 1
            break

print(f"Part2 - Safecount: {pt2}")
