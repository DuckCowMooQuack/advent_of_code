steps = ["r", "o", "y", "g", "b", "v"]

with open ("list_part02", "r", encoding="utf-8") as file:
    coords = file.read().strip()

rearranged = ""
for color in ["r", "v", "b", "g", "y", "o"]:
    rearranged += color * coords.count(color)

count = 0
position = 0

for coord in rearranged:
    forward = 0

    for step in steps:
        position += 1

        if position == len(steps):
            position = 0

        forward += 1

        if steps[position] == coord:
            break

    if forward == len(steps):
        backward = len(steps)
    else:
        backward = len(steps) - forward

    if backward > forward:
        count += backward
    else:
        count += forward

print(f"Logest count for {coords}: {count}")
