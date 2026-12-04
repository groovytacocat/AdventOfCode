def solve(text):
    ans = 0
    for k in range(1, len(text) + 1):
        if all(len(set(text[i::k]) - {"?"}) <= 1 for i in range(k)):
            ans += k
            break
    return k


with open("input.txt", "r") as f:
    day_one = 0

    data = [line.strip() for line in f]
    for barcode in data:
        day_one += solve(barcode)

    part_2 = "".join(data)
    day_two = solve(part_2)

print(f"Day 1: {day_one}")
print(f"Day 2: {day_two}")
