from collections import Counter
from pathlib import Path
from math import prod

ids = map(
    int, Path("input.txt").read_text().strip().split()
)

counts = Counter(ids)
top_three = counts.most_common(3)

# Part 2 - get the least three
bottom_three = counts.most_common()[-3:]

top_three_prod = prod(
    item for item, _ in top_three
)

bottom_three_prod = prod(
    item for item, _ in bottom_three
)

print(f"Top 3: {top_three_prod}")
print(f"Bottom 3: {bottom_three_prod}")