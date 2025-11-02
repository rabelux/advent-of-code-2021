left = []
right = []

with open(r"input/01.txt",'r') as textfile:
    for line in textfile:
        l, r = line.split()
        left.append(int(l))
        right.append(int(r))
        
# Part 1
sum = 0
for l, r in zip(sorted(left), sorted(right)):
    sum += r-l if r>l else l-r

print(f"Solution Part 1: {sum}")

## Part 2
sim = 0
for l in left:
    sim += l * right.count(l)

print(f"Solution Part 2: {sim}")
