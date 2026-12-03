with open("input.txt", "r") as f:
    # matrix = [list(line.strip()) for line in f if line.strip()]
    hashes = {
        (r, c) for r, row in enumerate(f) for c, val in enumerate(row) if val == "#"
    }

p1_squares = 0
squares = 0

for row, col in hashes:
    for r2, c2 in hashes:
        dr, dc = (r2 - row, c2 - col)
        if dr > 0 and dc >= 0 and {(row + dc, col - dr), (r2 + dc, c2 - dr)} <= hashes:
            squares += 1
            if dc == 0:
                p1_squares += 1

print(f"Part 1: {p1_squares}\nPart 2: {squares}")
