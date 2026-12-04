# Repeating patterns with a wildcard
from pathlib import Path

tests = {
    "rgbrgbrgbr" : 3,
    "o??v???y" : 5,
    "??bg?v??" : 4,
    "r" : 1,
    "?" : 1,
    "rg": 2,
    "rgb": 3,
    "rrrr": 1,
    "roygvb": 6

}

"""

We say the printer uses k instructions so every spot in the barcode means that we have some 
j = i % k

But the wildcard means it could be anything

"""


def part1(barcode):
    # Find minimum number of instructions that can repeat to make the barcode

    # k is the number of instructions (ie the period)
    # Brute force all possible periods
    for k in range(1, len(barcode)+1):
        # Will need to track the exitsing patters
        seen = dict()
        is_valid = True
        # We need to see if this period works by looking at each element
        for idx, color in enumerate(barcode):
            # If its a question mark it can be anything
            if color == "?":
                continue

            position = idx % k
            # See if we saw this color at the period before
            if position in seen and seen[position] != color:
                is_valid = False
                break

            seen[position] = color

        if is_valid:
            return k

print("testing")
for k, v in tests.items():
    if part1(k) != v:
        print(k, part1(k), v)

# Part 1:
inputs = Path("input.txt").read_text().splitlines()
lens = [part1(x) for x in inputs]
print(f"Part 1: {sum(lens)}")

# This part 2 seems too easy?
print(f"Part 2: {part1(''.join(inputs))}")