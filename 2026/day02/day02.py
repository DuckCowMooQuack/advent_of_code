steps = ["r", "o", "y", "g", "b", "v"]

with open ("list", "r", encoding="utf-8") as file:
    coords = file.read().strip()

count = 0
position = 0

for coord in coords:
    for step in steps:
        position += 1

        if position == len(steps):
            position = 0

        count += 1

        if steps[position] == coord:
            break

print(f"Count for {coords}: {count}")
