from collections import Counter
from functools import partial

waypoint = "roygbv"

way_dict = {char: idx for idx, char in enumerate(waypoint)}

f = open("input.txt")


def distance_from(start, end):
    return ((way_dict[end] - way_dict[start] - 1) % 6) + 1


for line in f:
    program = line.strip()

f.close()

dist = 0
for c in program:
    dist += distance_from(waypoint[dist % 6], c)

print(f"Part 1: {dist}")

counts = Counter(program)

cur = "r"
dist = 0
while counts:
    choice = max(counts, key=partial(distance_from, cur))
    dist += distance_from(cur, choice) + ((counts[choice] - 1) * 6)
    counts.pop(choice, None)
    cur = choice

print(f"Part 2: {dist}")
