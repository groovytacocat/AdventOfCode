from collections import Counter
import math

data_file = "input.txt"

items = []

f = open(data_file)

for line in f:
    items.append(int(line.strip()))

f.close()

counts = Counter(items)

part1 = math.prod([x[0] for x in counts.most_common(3)])

part2 = math.prod([x[0] for x in counts.most_common()[: -3 - 1 : -1]])

print(f"Part 1: {part1}\nPart 2: {part2}")
