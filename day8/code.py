from pathlib import Path
from math import isqrt
test = """Seed: abcde
Password start: 60
Password length: 8
""".split("\n")
day8 = Path("input.txt").read_text().splitlines()

def parse_input(input):
    out1 = input[0].split(":")[-1].strip()
    out2 = int(input[1].split(":")[-1])
    out3 = int(input[2].split(":")[-1])
    return out1, out2, out3


def stepn(n, current):
    to_copy = current[n:n+n+1]
    current += to_copy[::-1]
    return current

def part1(input):

    seed, start, length = parse_input(input)
    encrypted = seed
    n = 0
    while len(encrypted) < start + length + 1:
        encrypted = stepn(n, encrypted)
        n+=1

    return encrypted[start-1:start+length-1]


# Okay I can't brute force Part 2
# I'm seeing that we can find what chunk a given letter is in based on
# S(nth step) = S(initial_length) + n(n+1)/2
# This means that n scales as a square root of S_n
# More specifically
# 2n = sqrt(8(S_n-S0)+1)-1

# Example using the sample input of seed abcde (S0=5)
# 8 -> we know this should be the length after step 2
# sqrt(8*(8-5) + 1) = 2
# For rounding we can use isqrt


# But we need to map each letter to an initial position
# At each jump the string is s + s[n:2n+1][::-1]
# We can actually work that the position = 2n- (ofset in string)
# position = 2n - (p - S_n)
#
# So in our example with the seed, if we wanted to find position 9, which we know is in step 3 (step 2 with 0 indexed n)
#
# so position = 2*2 - (9-8) = 3
# we know that s is in the seed so we can take s[3]
#
# If it were outside the seed we would need to fold it back in until it was

def part2(input, offset=100000000000000):
    seed, start, length = parse_input(input)
    S0 = len(seed)
    out = ''
    for p in range(start - 1 + offset, start-1+offset + length):
        while p >= S0:
            n = (isqrt(8 * (p-S0) + 1)-1)//2
            S_n = S0 + n * (n + 1) // 2
            p = 2 * n - (p - S_n)
        out += seed[p]
    return out


assert part2(test, 0) == part1(test)
print(part1(test))

print(f"Part1: {part1(day8)}")

assert part2(day8, 0) == part1(day8)
print(f"Part2: {part2(day8)}")
