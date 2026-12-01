from collections import Counter

with open ("list_part02", "r", encoding="utf-8") as file:
    content = file.read().splitlines()

counts = dict(Counter(content))

max_key = None
max_val = float("-inf")

sorted_counts = dict(
    sorted(counts.items(), key=lambda item: item[1], reverse=True)
)

print(sorted_counts)

total = 1

for key in list(sorted_counts)[-3:]:
    num_key = int(key)
    total *= num_key

print(f"Total: {total}")
