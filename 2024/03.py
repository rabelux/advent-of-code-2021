import re
from operator import mul


P = re.compile(r'mul\((\d{1,3}),(\d{1,3})\)')


def count(txt: str):
    return sum(int(x) * int(y) for x, y in P.findall(txt))


with open(r"input/03.txt",'r') as f:
    text = f.read()



# Part 1
print(f"Part 1: {count(text)}")

# Part 2
p_del = re.compile(r'don\'t\(\).*?(do\(\)|$)', re.S)
print(f"Part 2: {count(p_del.sub('', text))}")
